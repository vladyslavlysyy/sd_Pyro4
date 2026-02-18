import Pyro4

@Pyro4.expose
class Observer(object):
	def update(self, message):
		print(f"SERVIDOR!: {message}")

daemon = Pyro4.Daemon()
mi_uri = daemon.register(Observer)

ns = Pyro4.locateNS()
servidor_observable = Pyro4.Proxy(ns.lookup("example.observable"))

print("Registrandome en eñ servidor...")
servidor_observable.register(mi_uri)

print("Observador esta listo y esperando notificaciones...")
daemon.requestLoop()
