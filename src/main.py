import click

from commands.user import user_management
from commands.service import services
from commands.find import find


@click.group()
def main():
    '''
    Linux Cli tool
    
    A command-line tool for managing Linux user, Services and Searching Directories
    '''
    pass

main.add_command(user_management)
main.add_command(services)
main.add_command(find)


if __name__ == "__main__":
    main()