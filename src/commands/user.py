import click
import subprocess

#option 1 --> user management
@click.command()
@click.argument('operation')
@click.option("-n", "--name", help="Username")
def user_management(operation, name):

    '''
    tools:
    - adduser
    - deluser
    - changeusername
    - passwd
    '''

    if operation == 'adduser':

        user_exist = subprocess.run(['id', name], capture_output=True)

        if user_exist.returncode == 0:
            click.echo("Username Already taken, try another username!")
        else:
            password = click.prompt("Enter your password", hide_input=True)
            subprocess.run(["sudo","useradd", '-p', password, name])
            click.echo("User Successfully created.")

    elif operation == 'deluser':

        
        user_exist = subprocess.run(['id', name], capture_output=True)
        
        if user_exist.returncode != 0:
            click.echo("The User you just entered doesn't exists")

        else:
            subprocess.run(["sudo", "userdel", "-r", name], capture_output=True)
            click.echo(f"{name} Successfully Deleted.")

    elif operation == 'changeusername':


        user_exist = subprocess.run(['id', name], capture_output=True)

        if user_exist.returncode != 0:
            click.echo("The User you just entered doesn't exists")

        else:
            new_username = click.prompt("Enter new username")
            subprocess.run(["sudo", "usermod","-l" , new_username, name],capture_output=True)
            click.echo(f"Username Successfully changed to --> {new_username}.")

    elif operation == 'passwd':

        user_exist = subprocess.run(['id', name], capture_output=True)

        if user_exist.returncode != 0:
            click.echo("The Username you just entered doesn't exists.")
        else:
            new_password = click.prompt("Enter new password", hide_input=True, confirmation_prompt=True)
            subprocess.run(["sudo", "passwd", name, new_password],capture_output=True)
            click.echo(f"The password for user {name} Successfully changed.")
