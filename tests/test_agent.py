
import pytest
from agent import run_agent



test_cases = [
    {
        "request": "Cancel order 1001",
        "expected_names": ["get_order", "cancel_order"],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001}
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 2
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "expected_names": ["get_order", "issue_refund"],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0}
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 2
    },
    {
        "request": "Cancel order 2002",
        "expected_names": ["get_order"],
        "expected_args": [
            {"order_id": 2002}
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 1
    },
    {
        "request": "What is the status of order 1003?",
        "expected_names": ["get_order"],
        "expected_args": [
            {"order_id": 1003}
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 1
    }
]
#Test that correct tools are called
@pytest.mark.parametrize("case", test_cases)
def test_correct_tools_called(case):

    result = run_agent(case["request"])

    actual_names = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_names == case["expected_names"], (
        f"Wrong tools called for: {case['request']}. "
        f"Expected {case['expected_names']}, "
        f"but got {actual_names}"
    )

#Test argument is correct
@pytest.mark.parametrize("case", test_cases)
def test_correct_tool_arguments(case):

    result = run_agent(case["request"])

    actual_args = [
        call["args"] for call in result["tool_calls"]
    ]

    assert actual_args == case["expected_args"], (
        f"Wrong arguments for: {case['request']}. "
        f"Expected {case['expected_args']}, "
        f"but got {actual_args}"
    )
#Test final order status
@pytest.mark.parametrize("case", test_cases)
def test_correct_order_statuses(case):

    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"], (
        f"Wrong order statuses after: {case['request']}. "
        f"Expected {case['expected_orders']}, "
        f"but got {result['orders']}"
    )

#Test maximum number of steps
