import re
from typing import Dict, Iterable, List, Tuple

Interval = Tuple[int, int]
LinkageAnalysis = Dict[str, List[Interval]]


def parse_group_intervals(input_string: str) -> LinkageAnalysis:
    """Parse interval data and return a mapping of group name -> intervals."""
    regex = r'([A-Za-z0-9_\.\-]+)\s+(\d+)\s+(\d+)'
    group_intervals: LinkageAnalysis = {}

    for name, start_str, end_str in re.findall(regex, input_string):
        start = int(start_str)
        end = int(end_str)
        if start > end:
            start, end = end, start

        group_intervals.setdefault(name, []).append((start, end))

    return group_intervals


def merge_intervals(intervals: Iterable[Interval]) -> List[Interval]:
    """Merge overlapping or adjacent inclusive intervals."""
    sorted_intervals = sorted(intervals, key=lambda x: (x[0], x[1]))
    merged: List[Interval] = []

    for start, end in sorted_intervals:
        if not merged:
            merged.append((start, end))
            continue

        last_start, last_end = merged[-1]
        if start <= last_end + 1:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))

    return merged


def find_gaps(merged_intervals: List[Interval], sequence_length: int) -> List[Interval]:
    """Return inclusive gaps between merged intervals within the full sequence range."""
    gaps: List[Interval] = []
    if sequence_length < 1:
        return gaps

    expected_start = 1
    for start, end in merged_intervals:
        if expected_start < start:
            gaps.append((expected_start, start - 1))
        expected_start = end + 1

    if expected_start <= sequence_length:
        gaps.append((expected_start, sequence_length))

    return gaps


def interval_length(interval: Interval) -> int:
    """Return the inclusive length of an interval."""
    return interval[1] - interval[0] + 1


def analyze_intervals(intervals: Iterable[Interval], sequence_length: int) -> Dict[str, object]:
    """Analyze coverage intervals and compute gap statistics."""
    merged_intervals = merge_intervals(intervals)
    gaps = find_gaps(merged_intervals, sequence_length)

    covered_length = sum(interval_length(interval) for interval in merged_intervals)
    missing_length = sum(interval_length(gap) for gap in gaps)
    match_percentage = (covered_length / sequence_length * 100) if sequence_length > 0 else 0.0

    return {
        'merged_intervals': merged_intervals,
        'gaps': gaps,
        'total_missing_bases': missing_length,
        'match_percentage': match_percentage,
        'gaps_count': len(gaps),
        'covered_length': covered_length,
    }


def perform_full_analysis(input_data_string: str, sequence_length: int) -> Dict[str, object]:
    """Compute overall coverage and per-group analysis from raw interval text."""
    group_intervals = parse_group_intervals(input_data_string)
    all_intervals: List[Interval] = [interval for intervals in group_intervals.values() for interval in intervals]

    general_analysis = analyze_intervals(all_intervals, sequence_length)

    linkage_group_analysis = []
    for group_name, intervals in group_intervals.items():
        group_analysis = analyze_intervals(intervals, sequence_length)
        linkage_group_analysis.append({
            'group_name': group_name,
            'match_pct': group_analysis['match_percentage'],
            'merged_intervals': group_analysis['merged_intervals'],
            'covered_length': group_analysis['covered_length'],
            'gaps': group_analysis['gaps'],
            'gaps_count': group_analysis['gaps_count'],
        })

    linkage_group_analysis.sort(key=lambda item: item['covered_length'], reverse=True)

    return {
        'general_analysis': general_analysis,
        'linkage_group_analysis': linkage_group_analysis,
    }


def print_analysis_results(analysis_results):
    """Print a summary of general and per-group analysis results."""
    general = analysis_results['general_analysis']

    print("--- General Analysis ---")
    print(f"Total missing bases: {general['total_missing_bases']}")
    print(f"Match percentage: {general['match_percentage']:.2f}%")
    print(f"Total gaps: {general['gaps_count']}")
    print(f"Gaps: {general['gaps']}")
    print("-" * 40)

    print("\n--- Linkage Group Analysis ---")
    for result in analysis_results['linkage_group_analysis']:
        print(f"\nLinkage group: {result['group_name']}")
        print(f"  Match percentage: {result['match_pct']:.2f}%")
        print(f"  Covered length: {result['covered_length']}")
        if result['merged_intervals']:
            range_str = ", ".join([f"({start}-{end})" for start, end in result['merged_intervals']])
            print(f"  Covered intervals: {range_str}")
        else:
            print("  Covered intervals: none")
