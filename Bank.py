accounts = {

}

while True:
    print("\nWelcome to Generic Bank"
        "\n1. Check Balance"
        "\n2. Add Account"
        "\n3. Deposit"
        "\n4. Withdraw"
        "\n5. Delete Account"
        "\n6. Exit" )

    user_input = int(input('Enter Your Choice:'))

    if user_input == 1:
        account_name = input("Enter your Account name (LastNameFirstInitial):")
        if account_name in accounts:
            print(f'Balance is {accounts[account_name]:.2f}')
        else:
            print('Account Not Found')

    elif user_input == 2:
        account_name = input('Enter your Account Name (LastNameFirstInitial):')
        initial_deposit = float(input('Enter Your Initial Deposit:'))
        accounts[account_name] = initial_deposit
        print(f'Account {account_name} added with ${initial_deposit:.2f}')

    elif user_input == 3:
        account_name = input('Enter your Account Name (LastNameFirstInitial):')
        if account_name in accounts:
            deposit = float(input('Enter Your Deposit:'))
            accounts[account_name] = accounts[account_name] + deposit
            print(f'Account {account_name} added ${deposit:.2f}')
            print(f'New balance is ${accounts[account_name]:.2f}')
        else:
            print('Account Not Found')

    elif user_input == 4:
        account_name = input('Enter your Account Name (LastNameFirstInitial):')
        if account_name in accounts:
            withdraw = float(input('Enter Your Withdrawal:'))
            accounts[account_name] = accounts[account_name] - withdraw
            print(f'Account {account_name} withdrew ${withdraw:.2f}')
            print(f'New balance is ${accounts[account_name]:.2f}')
        else:
            print('Account Not Found')

    elif user_input == 5:
        account_name = input('Enter your Account Name (LastNameFirstInitial):')
        if account_name in accounts:
            del accounts[account_name]
            print(account_name, 'deleted.')
        else:
            print('Account Not Found')
    elif user_input == 6:
        print('Goodbye')
        break

    else:
        print('Invalid choice. Try again.')


