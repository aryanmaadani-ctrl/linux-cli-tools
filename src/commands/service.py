import click
import subprocess
import logging

logger = logging.getLogger(__name__)


#option 2 --> service management
@click.command()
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