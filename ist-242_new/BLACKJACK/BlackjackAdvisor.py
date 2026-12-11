from tkinter import messagebox


def _default_hand_total(values):
    """Fallback hand total calculator if none is passed in."""
    total = sum(values)
    aces = values.count(11)

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


class BlackjackAdvisor:
    """Educational basic-strategy helper for evaluating player hands."""

    def __init__(self, total_fn=None):
        # Accepts your main script's hand_total function, or uses the fallback
        self.total_fn = total_fn or _default_hand_total

    def is_soft_hand(self, values):
        """Return True if the hand has an Ace currently worth 11 without busting."""
        return 11 in values and sum(values) <= 21

    def get_basic_strategy_hint(self, player_values, dealer_upcard):
        """Return (action, reason) for Hit vs. Stand based on basic strategy."""
        total = self.total_fn(player_values)
        soft = self.is_soft_hand(player_values)
        upcard = dealer_upcard  # 2..10, or 11 for Ace

        if len(player_values) < 2:
            return "WAIT", "Deal at least two cards first."

        # Soft totals (an Ace is currently counted as 11)
        if soft:
            if total >= 19:
                return "STAND", f"Soft {total} is strong; drawing risks ending up with a weaker hand."
            if total == 18:
                if upcard in (9, 10, 11):
                    return "HIT", f"Soft 18 against dealer {upcard} is vulnerable; hitting can improve it."
                return "STAND", f"Soft 18 is solid against dealer {upcard} (2-8)."
            return "HIT", f"Soft {total} cannot bust on one card; hit to build a higher total."

        # Hard totals
        if total >= 17:
            return "STAND", f"Hard {total} has a high risk of busting if you hit."
        if 13 <= total <= 16:
            if 2 <= upcard <= 6:
                return "STAND", f"Dealer shows {upcard} (a bust card from 2-6); let the dealer risk busting."
            return "HIT", f"Hard {total} is risky to stand on against a strong dealer {upcard} (7-Ace)."
        if total == 12:
            if 4 <= upcard <= 6:
                return "STAND", f"Hard 12 against dealer {upcard} slightly favors standing."
            return "HIT", f"Hard 12 only busts on 10-value cards against dealer {upcard}."

        return "HIT", f"Hard {total} is low enough that one more card safely builds your hand."

    def show_hint(self, player_values, dealer_values, is_round_over, parent=None):
        """Validate round state, log the hint, and display it in a message box."""
        if is_round_over:
            messagebox.showinfo("Hint", "This round is over. Click RESET to start a new hand.", parent=parent)
            return

        if not player_values or not dealer_values:
            messagebox.showinfo("Hint", "No active cards to evaluate yet.", parent=parent)
            return

        upcard = dealer_values[0]
        action, reason = self.get_basic_strategy_hint(player_values, upcard)
        total = self.total_fn(player_values)
        hand_type = "Soft" if self.is_soft_hand(player_values) else "Hard"
        upcard_label = "Ace" if upcard == 11 else str(upcard)

        print(f"[HINT] {hand_type} {total} vs Dealer {upcard_label} -> {action}: {reason}")
        messagebox.showinfo(
            "Basic Strategy Hint",
            f"Your Hand: {hand_type} {total}\n"
            f"Dealer Upcard: {upcard_label}\n\n"
            f"Recommended Move: {action}\n"
            f"Why: {reason}",
            parent=parent
        )
