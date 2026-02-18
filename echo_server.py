import Pyro4

@Pyro4.expose
class EchoServer(object):
	def echo(self, message):
		print(f"Mensaje recibido: {message}")
		return f"Echo de vuelta. {message}"

daemon = Pyro4.Daemon()

ns = Pyro4.locateNS()

uri = daemon.register(EchoServer)

ns.register("echo.server", uri)

print("EchoServer esta listo y esta esperando a las peticiones")

daemon.requestLoop()
