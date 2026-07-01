import click
import subprocess

@click.group()
@click.help_option('--help','-h',help='We have created a tool in order to use some linux commands, you can use the following commands')
def main():
    '''Show my better message and exit'''
    pass


#option 1 --> user management
@main.command()
@click.argument('operation')
def usermanagement(operation):
    '''commands: adduser, deluser, changeusername, passwd'''
    pass



#option 2 --> service management
@main.command()
@click.argument('servicename')
def services(servicename):
    ''' commands: Enter the Operation and the name of the service '''
    pass



#option 3 --> check logs
@main.command()
@click.argument('logs')
def check_logs(logs):
    ''' checking logs'''
    pass



#option 4 -- find a file or directory on system

if __name__ == "__main__":
    main()