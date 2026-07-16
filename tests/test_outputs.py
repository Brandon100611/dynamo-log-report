import json
import re
from collections import Counter
from pathlib import Path

def get_expected_data():
    """Calculates the actual answers directly from the log file."""
    paths, ips, total = Counter(), set(), 0
    with open("/workspace/access.log") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m: paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]

def get_report_data():
    """Loads the agent's generated report."""
    report_path = Path("/workspace/report.json")
    assert report_path.exists(), "no report.json found in /workspace/"
    try:
        with open(report_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json is not a valid JSON format"

def test_request_count():
    """how many requests there were"""
    agent_data = get_report_data()
    expected_total, _, _ = get_expected_data()
    assert agent_data.get("requests") == expected_total, "Request count is incorrect or missing"

def test_clients_involved():
    """the clients involved"""
    agent_data = get_report_data()
    _, expected_ips, _ = get_expected_data()
    assert agent_data.get("clients") == expected_ips, "Client count is incorrect or missing"

def test_popular_pages():
    """which pages were popular"""
    agent_data = get_report_data()
    _, _, expected_page = get_expected_data()
    assert agent_data.get("pages") == expected_page, "Popular page is incorrect or missing"

