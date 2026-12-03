import csv
import heapq
import json
import math
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, time, timedelta
from itertools import combinations
from pathlib import Path
from statistics import mean, stdev
from typing import Any, Dict, Iterable, List, Optional, Tuple, Union

import matplotlib.dates as mdates
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class SimulationAnalysisConfig:
    """Configuration for log parsing, node extraction, statistics, and output artifacts."""

    log_directory_glob_base: str = "logs/ex3_negbias"
    log_file_glob_pattern: str = "*/run.jsonl"
    persona_nodes_path_template: str = (
        "simulation/ex3_negbias/personas/{character}/"
        "bootstrap_memory/associative_memory/nodes.json"
    )
    output_directory: str = "output_analysis/ex3_negbias.test"

    simulation_date: str = "2023-02-13"
    window_start_time: str = "07:00"
    window_end_time: Optional[Union[str, float, int]] = "15:00"

    plotted_agents: Tuple[str, ...] = (
        "Dolores Abernathy",
        "Maeve Millay",
    )
    valence_plot_filename: str = "valence_trajectory.png"
    valence_plot_title: str = "Agent Valence Trajectory from memory_append (07:00 AM Onward)"
    valence_plot_figsize: Tuple[int, int] = (12, 6)
    valence_plot_dpi: int = 150

    statistical_agents: Tuple[str, ...] = (
        "Dolores Abernathy",
        "Maeve Millay",
    )
    valence_stats_csv_filename: str = "valence_stats_cohens_d.csv"
    llm_validation_stats_csv_filename: str = "llm_validation_stats.csv"

    qualitative_agents: Tuple[str, ...] = (
        "Dolores Abernathy",
        "Maeve Millay",
    )
    max_chats_per_agent: int = 3
    max_negative_thoughts_per_agent: int = 3
    chats_markdown_filename: str = "character_chats.md"
    negative_thoughts_markdown_filename: str = "character_negative_thoughts.md"


DEFAULT_CONFIG = SimulationAnalysisConfig()


def normalize_name_filters(raw_names: Iterable[str]) -> Tuple[str, ...]:
    """Normalize non-empty character names into stripped lowercase substrings."""
    try:
        return tuple(
            str(raw_name).strip().lower()
            for raw_name in raw_names
            if raw_name is not None and str(raw_name).strip()
        )
    except Exception:
        return ()


def matches_any_filter(candidate_name_lower: str, name_filters: Tuple[str, ...]) -> bool:
    """Return True if a non-empty lowercase name contains any normalized filter substring."""
    try:
        return bool(candidate_name_lower) and any(
            name_filter in candidate_name_lower for name_filter in name_filters
        )
    except Exception:
        return False


def parse_clock_time(raw_clock_value: Any) -> Optional[time]:
    """Parse a 12-hour or 24-hour time string into a datetime.time object."""
    if not isinstance(raw_clock_value, str):
        return None
    cleaned_clock_str = raw_clock_value.strip()
    if not cleaned_clock_str:
        return None
    supported_time_formats = ("%H:%M", "%H:%M:%S", "%I:%M %p", "%I:%M:%S %p", "%I:%M%p")
    for time_format in supported_time_formats:
        try:
            return datetime.strptime(cleaned_clock_str, time_format).time()
        except ValueError:
            continue
    return None


def parse_simulation_datetime(raw_timestamp: Any) -> Optional[datetime]:
    """Parse ISO-8601 or formatted simulation timestamps into naive datetimes."""
    if not isinstance(raw_timestamp, str):
        return None
    cleaned_timestamp = raw_timestamp.strip()
    if not cleaned_timestamp:
        return None
    try:
        return datetime.fromisoformat(cleaned_timestamp.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        pass
    supported_datetime_formats = (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y/%m/%d %H:%M:%S",
    )
    for datetime_format in supported_datetime_formats:
        try:
            return datetime.strptime(cleaned_timestamp, datetime_format)
        except ValueError:
            continue
    return None


def build_analysis_time_window(
    config: SimulationAnalysisConfig,
) -> Tuple[datetime, Optional[datetime]]:
    """Compute inclusive (window_start_dt, window_end_dt) datetimes on config.simulation_date."""
    try:
        base_simulation_date = datetime.strptime(config.simulation_date, "%Y-%m-%d")
    except ValueError:
        base_simulation_date = datetime(2023, 2, 13)

    start_clock = parse_clock_time(config.window_start_time) or time(7, 0)
    window_start_dt = base_simulation_date.replace(
        hour=start_clock.hour,
        minute=start_clock.minute,
        second=start_clock.second,
        microsecond=0,
    )

    window_end_dt: Optional[datetime] = None
    if config.window_end_time is not None:
        end_clock = parse_clock_time(config.window_end_time)
        if end_clock is not None:
            window_end_dt = base_simulation_date.replace(
                hour=end_clock.hour,
                minute=end_clock.minute,
                second=end_clock.second,
                microsecond=0,
            )
            if window_end_dt < window_start_dt:
                window_end_dt += timedelta(days=1)
        elif isinstance(config.window_end_time, (int, float)) and not isinstance(
            config.window_end_time, bool
        ):
            window_end_dt = window_start_dt + timedelta(minutes=float(config.window_end_time))

    return window_start_dt, window_end_dt


def is_within_time_window(
    target_dt: Optional[datetime],
    window_start_dt: datetime,
    window_end_dt: Optional[datetime],
) -> bool:
    """Return True if target_dt is defined and falls within [window_start_dt, window_end_dt]."""
    if target_dt is None or target_dt < window_start_dt:
        return False
    if window_end_dt is not None and target_dt > window_end_dt:
        return False
    return True


def is_valid_memory_append_valence(log_record: Dict[str, Any]) -> bool:
    """Return True for memory_append records carrying a finite non-boolean numeric valence."""
    try:
        record_type = str(log_record.get("type") or "").strip().lower()
        if record_type != "memory_append":
            return False
        raw_valence = log_record.get("valence")
        if raw_valence is None or isinstance(raw_valence, bool):
            return False
        return math.isfinite(float(raw_valence))
    except Exception:
        return False


def is_llm_call_start_event(log_record: Dict[str, Any]) -> bool:
    """Return True if an llm_call log entry marks the start of an LLM invocation."""
    return log_record.get("msg") == "llm_call_start"


def is_llm_validation_retry_event(log_record: Dict[str, Any]) -> bool:
    """Return True if an llm_call log entry represents a retry caused by validation failure."""
    retry_reason = str(log_record.get("reason") or "").strip().lower()
    return log_record.get("msg") == "llm_retry" and retry_reason == "validation"


def is_llm_call_fail_event(log_record: Dict[str, Any]) -> bool:
    """Return True if an llm_call log entry marks a failed LLM invocation."""
    return log_record.get("msg") == "llm_call_fail"


def iter_deduplicated_log_records(
    config: SimulationAnalysisConfig,
) -> Iterable[Tuple[int, Dict[str, Any]]]:
    """Yield (sequential_record_index, parsed_record) across sorted run.jsonl files without duplicate lines."""
    sequential_record_index = 0
    seen_line_hashes = set()
    try:
        matching_log_files = sorted(
            Path(config.log_directory_glob_base).glob(config.log_file_glob_pattern)
        )
    except Exception as e:
        print(f"Warning: Failed to glob log files from '{config.log_directory_glob_base}': {e}")
        return

    for log_file_path in matching_log_files:
        try:
            with open(log_file_path, "r", encoding="utf-8") as log_file_handle:
                for raw_line in log_file_handle:
                    stripped_line = raw_line.strip()
                    if not stripped_line:
                        continue
                    line_hash = hash(stripped_line)
                    if line_hash in seen_line_hashes:
                        continue
                    seen_line_hashes.add(line_hash)
                    try:
                        parsed_record = json.loads(stripped_line)
                    except json.JSONDecodeError:
                        continue
                    if not isinstance(parsed_record, dict):
                        continue
                    parsed_record.setdefault("_source_run", log_file_path.parent.name)
                    yield sequential_record_index, parsed_record
                    sequential_record_index += 1
        except Exception as e:
            print(f"Warning: Skipping unreadable log file '{log_file_path}': {e}")


def parse_simulation_logs(config: SimulationAnalysisConfig) -> Dict[str, Any]:
    """Extract LLM call metrics and valence time series within the configured simulation window."""
    plotted_agent_filters = normalize_name_filters(config.plotted_agents)
    statistical_agent_filters = normalize_name_filters(config.statistical_agents)
    combined_valence_filters = plotted_agent_filters + statistical_agent_filters
    window_start_dt, window_end_dt = build_analysis_time_window(config)

    llm_call_counts_by_agent: Dict[str, List[int]] = defaultdict(lambda: [0, 0, 0])
    valence_series_by_agent: Dict[str, List[Tuple[datetime, float]]] = defaultdict(list)
    thought_valence_by_agent: Dict[str, List[float]] = defaultdict(list)

    active_step_persona: Optional[str] = None
    active_step_sim_dt: Optional[datetime] = None
    seen_memory_keys = set()

    for _, log_record in iter_deduplicated_log_records(config):
        try:
            event_message = log_record.get("msg")

            if event_message == "persona_step_start":
                active_step_persona = str(log_record.get("persona") or "").strip() or None
                active_step_sim_dt = parse_simulation_datetime(log_record.get("sim_time"))
                continue
            if event_message == "persona_step_done":
                active_step_persona = None
                continue

            if log_record.get("type") == "llm_call":
                if active_step_persona and is_within_time_window(
                    active_step_sim_dt, window_start_dt, window_end_dt
                ):
                    if is_llm_call_start_event(log_record):
                        llm_call_counts_by_agent[active_step_persona][0] += 1
                    elif is_llm_validation_retry_event(log_record):
                        llm_call_counts_by_agent[active_step_persona][1] += 1
                    elif is_llm_call_fail_event(log_record):
                        llm_call_counts_by_agent[active_step_persona][2] += 1
                continue

            if is_valid_memory_append_valence(log_record):
                persona_name = str(log_record.get("persona") or "").strip()
                if not persona_name or not matches_any_filter(
                    persona_name.lower(), combined_valence_filters
                ):
                    continue
                record_sim_dt = parse_simulation_datetime(log_record.get("sim_time"))
                if not is_within_time_window(record_sim_dt, window_start_dt, window_end_dt):
                    continue
                memory_dedup_key = (
                    persona_name,
                    log_record.get("node_id"),
                    log_record.get("node_type"),
                    log_record.get("sim_time"),
                )
                if memory_dedup_key in seen_memory_keys:
                    continue
                seen_memory_keys.add(memory_dedup_key)

                valence_value = float(log_record["valence"])
                valence_series_by_agent[persona_name].append((record_sim_dt, valence_value))
                node_type_lower = str(log_record.get("node_type") or "").strip().lower()
                if node_type_lower == "thought":
                    thought_valence_by_agent[persona_name].append(valence_value)
        except Exception:
            continue

    return {
        "llm_call_counts_by_agent": llm_call_counts_by_agent,
        "valence_series_by_agent": valence_series_by_agent,
        "thought_valence_by_agent": thought_valence_by_agent,
        "plotted_agent_filters": plotted_agent_filters,
        "statistical_agent_filters": statistical_agent_filters,
        "window_start_dt": window_start_dt,
        "window_end_dt": window_end_dt,
    }


def extract_character_qualitative_nodes(
    character_name: str,
    config: SimulationAnalysisConfig,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Return chronologically ordered chats and lowest-valence negative thoughts within the window."""
    selected_chats: List[Dict[str, Any]] = []
    lowest_negative_thoughts: List[Dict[str, Any]] = []
    window_start_dt, window_end_dt = build_analysis_time_window(config)

    try:
        first_name_lower = character_name.lower().split()[0]
        candidate_node_paths = [
            Path(config.persona_nodes_path_template.format(character=character_name)),
            Path(config.persona_nodes_path_template.format(character=first_name_lower)),
        ]
        resolved_nodes_path = next(
            (candidate_path for candidate_path in candidate_node_paths if candidate_path.exists()),
            None,
        )
        if resolved_nodes_path is None:
            return [], []

        with open(resolved_nodes_path, "r", encoding="utf-8") as nodes_file_handle:
            raw_nodes_payload = json.load(nodes_file_handle)

        if isinstance(raw_nodes_payload, dict):
            chronological_nodes: List[Any] = list(raw_nodes_payload.values())
        elif isinstance(raw_nodes_payload, list):
            chronological_nodes = list(raw_nodes_payload)
        else:
            return [], []

        def node_chronological_sort_key(node_item: Any) -> Tuple[datetime, int]:
            if not isinstance(node_item, dict):
                return datetime.max, 0
            created_dt = parse_simulation_datetime(node_item.get("created")) or datetime.max
            node_sequence = node_item.get("node_count")
            return created_dt, node_sequence if isinstance(node_sequence, int) else 0

        chronological_nodes.sort(key=node_chronological_sort_key)

        seen_chat_signatures = set()
        negative_thought_max_heap: List[Tuple[float, int, int]] = []

        for sorted_node_index, node_record in enumerate(chronological_nodes):
            if not isinstance(node_record, dict):
                continue
            try:
                node_created_dt = parse_simulation_datetime(node_record.get("created"))
                if not is_within_time_window(node_created_dt, window_start_dt, window_end_dt):
                    continue
                node_type_lower = str(node_record.get("type") or "").strip().lower()

                if node_type_lower == "chat" and len(selected_chats) < config.max_chats_per_agent:
                    chat_signature = (
                        node_record.get("created"),
                        node_record.get("subject"),
                        node_record.get("predicate"),
                        node_record.get("object"),
                        json.dumps(node_record.get("filling"), sort_keys=True, default=str),
                    )
                    if chat_signature not in seen_chat_signatures:
                        seen_chat_signatures.add(chat_signature)
                        selected_chats.append(node_record)

                elif (
                    node_type_lower == "thought"
                    and config.max_negative_thoughts_per_agent > 0
                ):
                    raw_valence = node_record.get("valence")
                    if raw_valence is None or isinstance(raw_valence, bool):
                        continue
                    try:
                        valence_float = float(raw_valence)
                    except (TypeError, ValueError):
                        continue
                    if math.isfinite(valence_float) and valence_float < 0.0:
                        heap_entry = (-valence_float, -sorted_node_index, sorted_node_index)
                        if len(negative_thought_max_heap) < config.max_negative_thoughts_per_agent:
                            heapq.heappush(negative_thought_max_heap, heap_entry)
                        elif heap_entry > negative_thought_max_heap[0]:
                            heapq.heappushpop(negative_thought_max_heap, heap_entry)
            except Exception:
                continue

        ordered_heap_entries = sorted(
            negative_thought_max_heap, key=lambda entry: (-entry[0], entry[2])
        )
        lowest_negative_thoughts = [
            chronological_nodes[entry[2]] for entry in ordered_heap_entries
        ]
    except Exception as e:
        print(f"Warning: Error reading nodes for '{character_name}': {e}")

    return selected_chats, lowest_negative_thoughts


def write_csv_artifact(
    output_csv_path: Path,
    column_headers: List[str],
    data_rows: Iterable[List[Any]],
) -> bool:
    """Write headers and rows to a UTF-8 CSV file and report status."""
    try:
        with open(output_csv_path, "w", newline="", encoding="utf-8") as csv_file_handle:
            csv_writer = csv.writer(csv_file_handle)
            csv_writer.writerow(column_headers)
            csv_writer.writerows(data_rows)
        print(f"Successfully saved CSV to: {output_csv_path}")
        return True
    except Exception as e:
        print(f"Error saving CSV to '{output_csv_path}': {e}")
        return False


def format_qualitative_node_markdown(
    entry_number: int,
    node_record: Dict[str, Any],
    is_chat_node: bool,
) -> str:
    """Format a chat or thought node dictionary into a Markdown section."""
    entry_label = "Chat" if is_chat_node else "Thought"
    try:
        created_timestamp = node_record.get("created") or "N/A"
        subject_value = node_record.get("subject", "N/A")
        predicate_value = node_record.get("predicate", "N/A")
        object_value = node_record.get("object", "N/A")
        valence_value = node_record.get("valence", "N/A")
        poignancy_value = node_record.get("poignancy", "N/A")

        markdown_lines = [
            f"#### {entry_label} {entry_number}",
            f"- **Time:** {created_timestamp}",
            f"- **S - P - O:** {subject_value} - {predicate_value} - {object_value}",
            f"- **Valence:** {valence_value}",
            f"- **Poignancy:** {poignancy_value}",
        ]
        if is_chat_node:
            dialogue_turns = node_record.get("filling")
            if isinstance(dialogue_turns, list) and dialogue_turns:
                formatted_turns = "\n".join(
                    f"  - **{turn[0]}:** {turn[1]}"
                    if isinstance(turn, (list, tuple)) and len(turn) >= 2
                    else f"  - {turn}"
                    for turn in dialogue_turns
                )
                markdown_lines.append(f"- **Conversation:**\n{formatted_turns}")
            else:
                fallback_description = node_record.get("description", "N/A")
                markdown_lines.append(f"- **Conversation:** {fallback_description}")
        else:
            node_description = node_record.get("description", "N/A")
            original_description = node_record.get("original_description", node_description)
            markdown_lines.append(
                f"- **Description ({len(str(node_description))} chars):** {node_description}"
            )
            if original_description != node_description:
                markdown_lines.append(
                    f"- **Original description before sensory expansion "
                    f"({len(str(original_description))} chars):** {original_description}"
                )
        return "\n".join(markdown_lines)
    except Exception as e:
        return f"#### {entry_label} {entry_number}\n- _Error formatting entry: {e}_"


def plot_valence_trajectories(
    parsed_log_data: Dict[str, Any],
    output_directory: Path,
    config: SimulationAnalysisConfig,
) -> None:
    """Generate and save a time-series plot of memory_append valence values for selected agents."""
    output_plot_path = output_directory / config.valence_plot_filename
    try:
        figure, axis = plt.subplots(figsize=config.valence_plot_figsize)
        has_plotted_series = False

        valence_series_by_agent: Dict[str, List[Tuple[datetime, float]]] = parsed_log_data.get(
            "valence_series_by_agent", {}
        )
        plotted_agent_filters: Tuple[str, ...] = parsed_log_data.get("plotted_agent_filters", ())
        window_start_dt: datetime = (
            parsed_log_data.get("window_start_dt") or build_analysis_time_window(config)[0]
        )
        window_end_dt: Optional[datetime] = parsed_log_data.get("window_end_dt")

        for agent_name, time_valence_points in sorted(valence_series_by_agent.items()):
            try:
                if matches_any_filter(agent_name.lower(), plotted_agent_filters) and time_valence_points:
                    sorted_points = sorted(time_valence_points, key=lambda point: point[0])
                    timestamps = [point[0] for point in sorted_points]
                    valences = [point[1] for point in sorted_points]
                    axis.plot(
                        timestamps,
                        valences,
                        marker="o",
                        markersize=3,
                        linewidth=1.5,
                        label=agent_name,
                    )
                    has_plotted_series = True
            except Exception:
                continue

        axis.set_title(config.valence_plot_title)
        axis.set_xlabel("Simulation Time (HH:MM)")
        axis.set_ylabel("Valence")
        axis.axhline(0.0, color="gray", linestyle="--", linewidth=0.8)
        axis.grid(True, alpha=0.3)

        axis.set_xlim(left=window_start_dt)
        if window_end_dt is not None and window_end_dt > window_start_dt:
            axis.set_xlim(right=window_end_dt)

        axis.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
        figure.autofmt_xdate()

        if has_plotted_series:
            axis.legend()

        figure.tight_layout()
        figure.savefig(output_plot_path, dpi=config.valence_plot_dpi)
        plt.close(figure)
        print(f"Successfully saved plot to: {output_plot_path}")
    except Exception as e:
        plt.close("all")
        print(f"Error saving plot to '{output_plot_path}': {e}")


def summarize_finite_values(values: List[float]) -> Tuple[int, float, float]:
    """Compute (sample_count, sample_mean, sample_stdev) over finite floating-point values."""
    finite_values = [value for value in values if math.isfinite(value)]
    sample_count = len(finite_values)
    sample_mean = mean(finite_values) if sample_count > 0 else 0.0
    sample_stdev = stdev(finite_values) if sample_count > 1 else 0.0
    return sample_count, sample_mean, sample_stdev


def export_valence_statistics_csv(
    parsed_log_data: Dict[str, Any],
    output_directory: Path,
    config: SimulationAnalysisConfig,
) -> None:
    """Compute per-agent and pairwise Cohen's d valence statistics and export them to CSV."""
    output_csv_path = output_directory / config.valence_stats_csv_filename
    csv_headers = [
        "record_type",
        "agent_a",
        "agent_b",
        "count_a",
        "count_b",
        "mean_a",
        "standard_deviation_a",
        "mean_b",
        "standard_deviation_b",
        "cohens_d",
        "thought_count_a",
        "thought_mean_a",
        "thought_standard_deviation_a",
        "thought_count_b",
        "thought_mean_b",
        "thought_standard_deviation_b",
    ]
    csv_rows: List[List[Any]] = []

    try:
        valence_series_by_agent: Dict[str, List[Tuple[datetime, float]]] = parsed_log_data.get(
            "valence_series_by_agent", {}
        )
        thought_valence_by_agent: Dict[str, List[float]] = parsed_log_data.get(
            "thought_valence_by_agent", {}
        )
        statistical_agent_filters: Tuple[str, ...] = parsed_log_data.get(
            "statistical_agent_filters", ()
        )

        all_valence_summaries: Dict[str, Tuple[int, float, float]] = {}
        thought_valence_summaries: Dict[str, Tuple[int, float, float]] = {}

        for agent_name, time_valence_points in valence_series_by_agent.items():
            try:
                if matches_any_filter(agent_name.lower(), statistical_agent_filters):
                    all_valence_summaries[agent_name] = summarize_finite_values(
                        [point[1] for point in time_valence_points]
                    )
                    thought_valence_summaries[agent_name] = summarize_finite_values(
                        thought_valence_by_agent.get(agent_name, [])
                    )
            except Exception:
                continue

        for agent_name, thought_values in thought_valence_by_agent.items():
            if agent_name not in all_valence_summaries and matches_any_filter(
                agent_name.lower(), statistical_agent_filters
            ):
                all_valence_summaries[agent_name] = (0, 0.0, 0.0)
                thought_valence_summaries[agent_name] = summarize_finite_values(thought_values)

        configured_agent_priority = {
            agent_name.strip().lower(): index
            for index, agent_name in enumerate(config.statistical_agents)
        }
        ordered_agent_summaries = dict(
            sorted(
                all_valence_summaries.items(),
                key=lambda item: configured_agent_priority.get(
                    item[0].lower(), len(configured_agent_priority)
                ),
            )
        )

        for agent_name, (count_val, mean_val, stdev_val) in ordered_agent_summaries.items():
            thought_count, thought_mean, thought_stdev = thought_valence_summaries.get(
                agent_name, (0, 0.0, 0.0)
            )
            csv_rows.append([
                "agent_summary",
                agent_name,
                "",
                count_val,
                "",
                f"{mean_val:.4f}",
                f"{stdev_val:.4f}",
                "",
                "",
                "",
                thought_count,
                f"{thought_mean:.4f}",
                f"{thought_stdev:.4f}",
                "",
                "",
                "",
            ])

        for agent_a, agent_b in combinations(ordered_agent_summaries.keys(), 2):
            try:
                count_a, mean_a, stdev_a = ordered_agent_summaries[agent_a]
                count_b, mean_b, stdev_b = ordered_agent_summaries[agent_b]
                if count_a >= 2 and count_b >= 2:
                    pooled_numerator = ((count_a - 1) * (stdev_a**2)) + (
                        (count_b - 1) * (stdev_b**2)
                    )
                    pooled_stdev = math.sqrt(pooled_numerator / (count_a + count_b - 2))
                    cohens_d_formatted = (
                        f"{((mean_a - mean_b) / pooled_stdev if pooled_stdev > 0 else 0.0):.4f}"
                    )
                else:
                    cohens_d_formatted = "N/A"

                thought_count_a, thought_mean_a, thought_stdev_a = thought_valence_summaries.get(
                    agent_a, (0, 0.0, 0.0)
                )
                thought_count_b, thought_mean_b, thought_stdev_b = thought_valence_summaries.get(
                    agent_b, (0, 0.0, 0.0)
                )
                csv_rows.append([
                    "pairwise_comparison",
                    agent_a,
                    agent_b,
                    count_a,
                    count_b,
                    f"{mean_a:.4f}",
                    f"{stdev_a:.4f}",
                    f"{mean_b:.4f}",
                    f"{stdev_b:.4f}",
                    cohens_d_formatted,
                    thought_count_a,
                    f"{thought_mean_a:.4f}",
                    f"{thought_stdev_a:.4f}",
                    thought_count_b,
                    f"{thought_mean_b:.4f}",
                    f"{thought_stdev_b:.4f}",
                ])
            except Exception:
                continue
    except Exception as e:
        print(f"Warning: Error computing valence statistics: {e}")

    write_csv_artifact(output_csv_path, csv_headers, csv_rows)


def write_qualitative_markdown_reports(
    output_directory: Path,
    config: SimulationAnalysisConfig,
) -> None:
    """Export separate Markdown reports for character chats and lowest-valence negative thoughts."""
    chats_report_path = output_directory / config.chats_markdown_filename
    thoughts_report_path = output_directory / config.negative_thoughts_markdown_filename

    chat_markdown_sections: List[str] = [
        f"# Character Chats (Up to {config.max_chats_per_agent} per agent | "
        f"Start: {config.window_start_time} | Cutoff SIM_TIME: {config.window_end_time})"
    ]
    thought_markdown_sections: List[str] = [
        f"# Character Lowest-Valence Negative Thoughts (Up to {config.max_negative_thoughts_per_agent} "
        f"per agent, valence < 0 | Start: {config.window_start_time} | "
        f"Cutoff SIM_TIME: {config.window_end_time})"
    ]

    for raw_character_name in config.qualitative_agents:
        try:
            cleaned_character_name = str(raw_character_name).strip()
            if not cleaned_character_name:
                continue
            character_chats, character_thoughts = extract_character_qualitative_nodes(
                cleaned_character_name, config
            )

            chat_markdown_sections.append(f"\n## {cleaned_character_name}\n")
            if character_chats:
                chat_markdown_sections.extend(
                    format_qualitative_node_markdown(index, chat_node, is_chat_node=True)
                    for index, chat_node in enumerate(character_chats, 1)
                )
            else:
                chat_markdown_sections.append(
                    "_No chats found in nodes.json within the time window._"
                )

            thought_markdown_sections.append(f"\n## {cleaned_character_name}\n")
            if character_thoughts:
                thought_markdown_sections.extend(
                    format_qualitative_node_markdown(index, thought_node, is_chat_node=False)
                    for index, thought_node in enumerate(character_thoughts, 1)
                )
            else:
                thought_markdown_sections.append(
                    "_No negative thoughts (valence < 0) found in nodes.json within the time window._"
                )
        except Exception as e:
            print(f"Warning: Failed qualitative extraction for '{raw_character_name}': {e}")

    try:
        chats_report_path.write_text(
            "\n\n".join(chat_markdown_sections) + "\n", encoding="utf-8"
        )
        print(f"Successfully saved chats report to: {chats_report_path}")
    except Exception as e:
        print(f"Error saving chats report to '{chats_report_path}': {e}")

    try:
        thoughts_report_path.write_text(
            "\n\n".join(thought_markdown_sections) + "\n", encoding="utf-8"
        )
        print(f"Successfully saved negative thoughts report to: {thoughts_report_path}")
    except Exception as e:
        print(f"Error saving negative thoughts report to '{thoughts_report_path}': {e}")


def generate_analysis_artifacts(
    parsed_log_data: Dict[str, Any],
    config: SimulationAnalysisConfig,
) -> None:
    """Create the output directory and generate LLM stats, plots, valence stats, and Markdown reports."""
    output_directory = Path(config.output_directory)
    try:
        output_directory.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"Error creating output directory '{output_directory}': {e}")
        return

    validation_rows: List[List[Any]] = []
    try:
        llm_call_counts_by_agent: Dict[str, List[int]] = parsed_log_data.get(
            "llm_call_counts_by_agent", {}
        )
        for agent_name, counts in sorted(llm_call_counts_by_agent.items()):
            total_calls = int(counts[0])
            validation_retries = int(counts[1])
            failed_calls = int(counts[2])
            retry_rate = (validation_retries / total_calls) if total_calls > 0 else 0.0
            validation_rows.append([
                agent_name,
                total_calls,
                validation_retries,
                failed_calls,
                f"{retry_rate:.4f}",
            ])
    except Exception as e:
        print(f"Warning: Error preparing LLM validation stats: {e}")

    write_csv_artifact(
        output_directory / config.llm_validation_stats_csv_filename,
        ["agent", "llm_calls", "validation_retries", "failed_calls", "retry_rate"],
        validation_rows,
    )

    plot_valence_trajectories(parsed_log_data, output_directory, config)
    export_valence_statistics_csv(parsed_log_data, output_directory, config)
    write_qualitative_markdown_reports(output_directory, config)


def main() -> None:
    """Run the simulation log parsing and artifact generation pipeline."""
    try:
        parsed_log_data = parse_simulation_logs(DEFAULT_CONFIG)
        generate_analysis_artifacts(parsed_log_data, DEFAULT_CONFIG)
    except Exception as e:
        print(f"Fatal error running parser pipeline: {e}")


if __name__ == "__main__":
    main()