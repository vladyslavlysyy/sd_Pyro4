import Pyro4

echo_maker = Pyro4.Proxy("PYRONAME:echo.server")

respuesta = echo_maker.echo("Hello World")

print(respuesta)
