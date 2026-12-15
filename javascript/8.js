class BankAccount {
    constructor(name, balance) {
        this.name = name;
        this.balance = balance;
    }

    deposit(amount) {
        if (amount > 0) {
            this.balance += amount;
            console.log("Amount deposited:", amount);
        } else {
            console.log("Invalid deposit amount");
        }
    }

    withdraw(amount) {
        if (amount > 0 && amount <= this.balance) {
            this.balance -= amount;
            console.log("Amount withdrawn:", amount);
        } else {
            console.log("Insufficient balance or invalid amount");
        }
    }

    checkBalance() {
        console.log("Account Holder:", this.name);
        console.log("Current Balance:", this.balance);
    }
}

let account = new BankAccount("Atharva", 10000);

account.checkBalance();
account.deposit(5000);
account.withdraw(3000);
account.checkBalance();