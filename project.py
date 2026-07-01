import click
import subprocess
from shlex import split

@click.group()
@click.help_option('--help','-h',help='We have created a tool in order to use some linux commands, you can use the following commands')
def main():
    '''Show my better message and exit'''
    pass

#option 1 --> user management
@main.command()
@click.argument('operation')
def usermanagement(operation):

    '''adduser, deluser, changeusername, passwd'''

    if operation == 'adduser':

        username = click.prompt("Enter Username")
        user_exist = subprocess.run(['id', username], capture_output=True)

        if user_exist.returncode == 0:
            click.echo("Username Already taken, try another username!")
        else:
            password = click.prompt("Enter your password", hide_input=True)
            subprocess.run(["sudo","useradd", '-p', password, username])
            click.echo("User Successfully created.")

    elif operation == 'deluser':

        username = click.prompt("Enter The Username You want to DELETE")
        user_exist = subprocess.run(['id', username], capture_output=True)
        
        if user_exist.returncode != 0:
            click.echo("The User you just entered doesn't exists")

        else:
            subprocess.run(["sudo", "userdel", "-r", username], capture_output=True)
            click.echo("User Successfully Deleted.")

    elif operation == 'changeusername':

        username = click.prompt("Enter old Username that you want to modify")
        user_exist = subprocess.run(['id', username], capture_output=True)

        if user_exist.returncode != 0:
            click.echo("The User you just entered doesn't exists")

        else:
            new_username = click.prompt("Enter new username")
            subprocess.run(["sudo", "usermod","-l" , new_username, username],capture_output=True)
            click.echo(f"Username Successfully changed to --> {new_username}.")

    elif operation == 'passwd':
        username = click.prompt("Enter the Username which you want to modify their password")
        user_exist = subprocess.run(['id', username], capture_output=True)

        if user_exist.returncode != 0:
            click.echo("The Username you just entered doesn't exists.")
        else:
            new_password = click.prompt("Enter new password", hide_input=True, confirmation_prompt=True)
            subprocess.run(["sudo", "passwd", username, new_password],capture_output=True)
            click.echo(f"The password for user {username} Successfully changed.")


#option 2 --> service management
@main.command()
@click.argument('servicename')
def services(servicename):
    ''' commands: Enter the Operation and the name of the service '''
    service_exists = subprocess.run(["systemctl","status", servicename],capture_output=True)
    if "could not be found" in str(service_exists.stderr):
        click.echo(f"{servicename} Does not exist.")

    else:
        service_status = subprocess.Popen(("systemctl","status", servicename), stdout=subprocess.PIPE)
        output = subprocess.check_output(("grep", "-e" ,"active", "-e", "loaded"), stdin=service_status.stdout)
        
        if "running" in str(output) and "enabled" in str(output):
            click.echo(f"{servicename} status:")
            click.echo(output)

        elif "running" in str(output) and not "enabled" in str(output):
            click.echo(f"{servicename} status:")
            click.echo(output)

        elif not "running" in str(output) and "enabled" in str(output):
            click.echo(f"{servicename} status:")
            click.echo(output)

        elif not "running" in str(output) and not "enabled" in str(output):
            click.echo(f"{servicename} status:")
            click.echo(output)

        operation = click.prompt(f"Choose the operation you want to do with {servicename}")
        if str(operation) in ["start", "stop","enable","disable"]:
            subprocess.run(["sudo","systemctl",operation, servicename],capture_output=True)
            subprocess.run(["systemctl" , "status" , servicename])
        else:
            click.echo("Invalid Operation!")


#option 3 --> check logs
@main.command()
@click.argument('logs')
def check_logs(logs):
    ''' checking logs'''
    pass



#option 4 -- find a file or directory on system

if __name__ == "__main__":
    main()