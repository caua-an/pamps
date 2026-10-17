import typer
from rich.console import Console
from rich.table import Table
from sqlmodel import Session, select

from .security import get_password_hased
from .config import settings
from .db import engine
from .models import User

main = typer.Typer(name="Pamps CLI")



@main.command()
def shell():
    """ starts shell """
    _vars = {
        "settings": settings,
        "engine": engine,
        "select": select,
        "session": Session(select),
        "User": User,
    }
    
    typer.echo(f"Auto imports: {list(_vars.keys())}")
    
    try:
        from IPython import start_ipython
        
        start_ipython( argv=["--ipython-dir=/tmp", "--no-banner"], user_ns=_vars)
        
    
    except ImportError:
        import code
        
        code.InteractiveConsole(_vars).interact()
    
@main.command()
def user_list():
    """ List all users with a table"""
    
    table = Table(title="Pamps users")
    fields = ["username", "email"]
    for header in fields:
        table.add_column(header=header, style="green")
    
    with Session(engine) as session:
        users = session.exec(select(User))
        for user in users:
            table.add_row(user.username, user.email)
    
    Console().print(table)

@main.command()
def create_user(email:str, username:str, password:str):
    """ Create users"""    
    with Session(engine) as session:
        
        user = User(email=email, username=username, password=get_password_hased(password))
        session.add(user)
        session.commit()
        session.refresh(user)
        typer.echo(f"Created {username} user")
        return user
        