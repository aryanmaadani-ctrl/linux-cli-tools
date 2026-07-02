import click
import subprocess
import logging
import re

logging.basicConfig(filename='logs.txt', format='%(process)d-%(levelname)d-%(message)d-%(asctime)s')
logger = logging.getLogger(__name__)


@click.group()
@click.help_option('--help','-h',help='Show help message')
def main():
    '''
    Linux Cli tool
    
    A command-line tool for managing Linux user, Services and Searching Directories
    '''
    pass

#option 1 --> user management
@main.command()
@click.argument('operation')
def user_management(operation):

    '''
    tools:
    - adduser
    - deluser
    - changeusername
    - passwd
    '''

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
    '''
    tools: 
    - start
    - stop
    - enable
    - disable
    '''
    service_exists = subprocess.run(["systemctl","status", servicename],capture_output=True)
    if "could not be found" in str(service_exists.stderr):
        click.echo(f"{servicename} Does not exist.")
        logger.info("service does not exists")

    else:
        logger.info("service exists")
        service_status = subprocess.Popen(("systemctl","status", servicename), stdout=subprocess.PIPE)
        logger.info("service name captured from user")

        output = subprocess.check_output(("grep", "-e" ,"active", "-e", "loaded"), stdin=service_status.stdout)
        logger.info("status of the service getting checked...")

        click.echo(f"{servicename} status:")
        click.echo(output)
        logger.info("Displaying the status of service name")

        operation = click.prompt(f"Choose the operation you want to do with {servicename}")

        if str(operation) in ["start", "stop","enable","disable"]:
            subprocess.run(["sudo","systemctl",operation, servicename],capture_output=True)
            logs = subprocess.Popen(["journalctl", "-u", servicename], stdout=subprocess.PIPE)
            click.echo(subprocess.check_output(("tail","-n","5"), stdin=(logs.stdout)))
        else:
            click.echo("Invalid Operation!")

#option 3 --> find <filename>
@main.command()
@click.argument('name')
@click.option("--path", "-p", default="/", help="Path of the Directory to search")
def find(name,path):
    ''' Locate Directories by name'''
    find_output = subprocess.run(["find", path,"-name", name], capture_output=True)
    find_output = find_output.stdout.decode().split()
    pattern = re.compile(fr"/{name}$")
    for i in find_output:
        if re.search(pattern,i):
            click.echo(i)





#option 4 -- find a file or directory on system

if __name__ == "__main__":
    main()