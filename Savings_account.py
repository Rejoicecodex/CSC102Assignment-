class SavingsAccount {
    double balance;
    double withdrawLimit = 100;

    SavingsAccount(double amount) {
        balance = amount;
    }

    void withdraw(double amount) {
        balance = balance - amount;
        System.out.println("Withdrawn: $" + amount);
    }

    void displayBalance() {
        System.out.println("Balance: $" + balance);
    }
}

class MySavingsAccount extends SavingsAccount {

    MySavingsAccount(double amount) {
        super(amount);
    }

    @Override
    void withdraw(double amount) {

        if (amount > withdrawLimit) {
            System.out.println("Cannot withdraw more than $" + withdrawLimit);
        } else {
            balance = balance - amount;
            System.out.println("Withdrawal successful: $" + amount);
        }
    }
}

public class Main {
    public static void main(String[] args) {

        MySavingsAccount acc = new MySavingsAccount(500);

        acc.displayBalance();

        acc.withdraw(50);

        acc.withdraw(150);

        acc.displayBalance();
    }
}
