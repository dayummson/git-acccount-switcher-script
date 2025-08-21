import os

# Steps
# change the credentials
# logout using gh auth
# re sign in with a different account using gh auth


def get_non_empty_str(prompt):

    value = ""

    while value.strip() == "":
        value = input(prompt)

    return value


def logout():

    os.system("gh auth logout")


def set_credentials(name, email):
    os.system(f'git config --global user.name "{name}"')
    os.system(f'git config --global user.email "{email}"')


def show_current_config():
    os.system("git config --list")


def signin():
    # when signing in
    # make sure that you open your browser where the account
    # that you will be switched on is already opened
    # otherwise the default browser (may in some case has different account)
    # will be logged in instead of the account you want.
    os.system("gh auth login")


def main():

    logout()

    name = get_non_empty_str("Enter your github username: ")
    email = get_non_empty_str("Enter your github email: ")
    set_credentials(name, email)
    show_current_config()
    # when signing it with a browser, don't exit too early
    # wait for the terminal to settle otherwise you will
    # be still in pending state
    signin()


if __name__ == "__main__":
    main()
