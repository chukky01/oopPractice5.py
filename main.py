# ---------- ENCAPSULATION DEMONSTRATION ----------
# Part 1: BAD PRACTICE – direct attribute access
class BadBankAccount:
    def __init__(self, balance):
        self.balance = balance          # public attribute – anyone can mutate

# ---- outside world can set impossible/negative values ----
account = BadBankAccount(0.0)
account.balance = -1                  # no validation → negative balance allowed
print(account.balance)                # prints -1  (business rule broken)


# ---------- Part 2: GOOD PRACTICE – encapsulation ----------
class BankAccount:
    def __init__(self):
        self._balance = 0.0             # single underscore = "internal use only"

    # ---- READ-ONLY PUBLIC VIEW ----
    @property
    def balance(self):
        """Outside world can READ balance, but cannot assign directly."""
        return self._balance

    # ---- CONTROLLED DEPOSIT ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount deposited must be positive.")
        self._balance += amount         # internal state updated safely

    # ---- CONTROLLED WITHDRAWAL ----
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("The amount you wish to withdraw must be positive.")
        if amount > self._balance:      # insufficient-funds guard
            raise ValueError("Insufficient funds")
        self._balance -= amount


# ---------- USAGE DEMO ----------
account = BankAccount()
print(account.balance)      # 0.0  (read-only access)

account.deposit(1.99)       # validated deposit
print(account.balance)      # 1.99

account.withdraw(1)         # validated withdrawal
print(account.balance)      # 0.99  (negative or impossible values impossible)
