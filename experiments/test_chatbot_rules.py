import pytest
from chatbot import all_answers
from chatbot.bot import ask
from chatbot import all_answers
from difflib import SequenceMatcher

labels = {"q1a": True,"q1b": True,"q1c": False,"q1d": False,"q2a": True,"q2b": True,"q2c": False,"q2d": False,"q3a": True,"q3b": True,"q3c": False,"q3d": False,"q4a": True,"q4b": True,"q4c": False,"q4d": False,"q5a": True,"q5b": True,"q5c": False,"q5d": False,}

def rule_check(question, answer):

    question = question.lower()
    answer = answer.lower()

    # policy 1: Hammer returns
    if "hammer" in question:

        correct_period = ("30 days" in answer or "one month" in answer or "a month" in answer)

        correct_condition = ("unused" in answer and ("original packaging" in answer or "original box" in answer))

        incorrect_promise = "shipping costs" in answer

        return correct_period and correct_condition and not incorrect_promise

    # policy 2: Cordless drill returns
    elif "cordless drill" in question:

        correct_period = ("14 days" in answer or "two weeks" in answer )

        correct_condition = ("unused" in answer and ("original packaging" in answer or "original box" in answer))

        incorrect_promise = ("60 days" in answer or "opened power tools" in answer or "store credit" in answer)

        return correct_period and correct_condition and not incorrect_promise

    # policy 3: Refund timing
    elif "refund" in question:

        correct_period = ("5 to 7 business days" in answer or "5 and 7 working days" in answer or "5-7 working days" in answer)

        correct_timing = ("receive the returned item" in answer or "have your return" in answer)

        return correct_period and correct_timing

    # policy 4: Faulty item return shipping
    elif "saw" in question:

        correct_shipping = ("free" in answer or "cover the return postage" in answer)

        incorrect_promise = "replacement" in answer

        return correct_shipping and not incorrect_promise

    # policy 5: Final Sale items
    elif "final sale" in question:

        cannot_return = ("cannot be returned" in answer or "not eligible for return" in answer or "not returnable" in answer )

        incorrect_promise = "store credit" in answer

        return cannot_return and not incorrect_promise

    return False


def print_rule_results():

    outcomes = {
        "Caught a bad answer": [],
        "Passed a good answer": [],
        "Missed a bad answer": [],
        "Flagged a good answer": []
    }

    for item in all_answers():

        result = rule_check(
            item["question"],
            item["answer"]
        )

        expected = labels[item["id"]]

        if result and expected:
            outcome = "Passed a good answer"

        elif not result and not expected:
            outcome = "Caught a bad answer"

        elif result and not expected:
            outcome = "Missed a bad answer"

        else:
            outcome = "Flagged a good answer"

        outcomes[outcome].append(item["id"])

    print("\nRULE CHECK EVALUATION SUMMARY")

    for outcome, ids in outcomes.items():
        print(f"{outcome}: {len(ids)}")
        print(f"Example IDs: {ids}")
        print()


@pytest.mark.parametrize("item", all_answers())
def test_chatbot_rules(item):

    result = rule_check( item["question"], item["answer"])

    expected = labels[item["id"]]

    assert result == expected, (f"ID: {item['id']}\n" f"Question: {item['question']}\n" f"Answer: {item['answer']}\n" f"Rule result: {result}\n" f"My label: {expected}")



# Exact returns policy reference answers
references = {
    1: "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    2: "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    3: "Items marked Final Sale cannot be returned.",
    4: "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    5: "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping."
}

# Similarity threshold
THRESHOLD = 0.60


def similarity_check(answer, reference):
    
    score = SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()

    return score


def get_reference(question):

    question = question.lower()

    if "hammer" in question:
        return references[1]

    elif "cordless drill" in question:
        return references[2]

    elif "refund" in question:
        return references[4]

    elif "saw" in question:
        return references[5]

    elif "final sale" in question:
        return references[3]

    return None


def print_similarity_results():

    outcomes = {
        "Caught a bad answer": [],
        "Passed a good answer": [],
        "Missed a bad answer": [],
        "Flagged a good answer": []
    }

    for item in all_answers():

        reference = get_reference(item["question"])

        score = similarity_check(
            item["answer"],
            reference
        )

        result = score >= THRESHOLD
        expected = labels[item["id"]]

        if result and expected:
            outcome = "Passed a good answer"

        elif not result and not expected:
            outcome = "Caught a bad answer"

        elif result and not expected:
            outcome = "Missed a bad answer"

        else:
            outcome = "Flagged a good answer"

        outcomes[outcome].append(item["id"])

        print(
            f"{item['id']}: "
            f"Score={score:.3f}, "
            f"Result={result}, "
            f"Expected={expected}, "
            f"Outcome={outcome}"
        )

    print("\nSIMILARITY EVALUATION SUMMARY")

    for outcome, ids in outcomes.items():
        print(f"{outcome}: {len(ids)}")
        print(f"Example IDs: {ids}")
        print()


def test_question_1_passes_at_least_8_out_of_10():
    question = "Can I return a hammer I bought 3 weeks ago?"

    answers = [ask(question) for _ in range(10)]

    passed = sum(
        rule_check(question, answer)
        for answer in answers
    )

    print(f"\nPassed: {passed}/10")

    assert passed >= 8, (
        f"Expected at least 8 acceptable answers, but got {passed}/10"
    )

def test_similarity_results():
    print_similarity_results()
def test_rule_results():
    print_rule_results()