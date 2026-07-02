import click
import subprocess
import re

#option 3 --> find <filename>
@click.command()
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
