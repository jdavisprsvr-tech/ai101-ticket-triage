from collections import Counter
from tickets import load_tickets
from router import route_ticket


def accuracy(predict, tickets):
    correct = 0

    for ticket in tickets:
        if predict(ticket["text"]) == ticket["category"]:
            correct += 1

    return correct / len(tickets) if tickets else 0.0

def misses(predict, tickets):
    wrong_predictions = []

    for ticket in tickets:
        predicted = predict(ticket["text"])
        expected = ticket["category"]

        if predicted != expected:
            wrong_predictions.append({
                "id": ticket["id"],
                "text": ticket["text"],
                "expected": expected,
                "predicted": predicted
            })

    return wrong_predictions


if __name__ == "__main__":
    training_tickets = load_tickets("train")

    category_counts = Counter(
        ticket["category"] for ticket in training_tickets
    )

    majority_category = category_counts.most_common(1)[0][0]

    def predict_majority(text):
        return majority_category

    router_result = accuracy(route_ticket, training_tickets)
    baseline_result = accuracy(predict_majority, training_tickets)

    print(f"Majority category: {majority_category}")
    print(f"Training accuracy (router): {router_result:.2%}")
    print(f"Training accuracy (majority baseline): {baseline_result:.2%}")


    heldout_tickets = load_tickets("test")

    router_heldout = accuracy(route_ticket, heldout_tickets)
    baseline_heldout = accuracy(predict_majority, heldout_tickets)

    print(f"Held-out accuracy (router): {router_heldout:.2%}")
    print(f"Held-out accuracy (majority baseline): {baseline_heldout:.2%}")


    training_misses = misses(route_ticket, training_tickets)

    print(f"\nTotal training misses: {len(training_misses)}")

    for miss in training_misses[:8]:
        print(f"\nTicket: {miss['id']}")
        print(f"Text: {miss['text']}")
        print(f"Expected: {miss['expected']}")
        print(f"Predicted: {miss['predicted']}")