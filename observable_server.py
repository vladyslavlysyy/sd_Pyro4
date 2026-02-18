import Pyro4

@Pyro4.expose
@Pyro4.behavior(instance_mode="single")
class Observable(object):
	def __init__(self):
		self.observers = []

	def register(self, observer_uri):
		if observer_uri in self.observers:
			self.observers.append(observer_uri)
			print(f"Nuevo observador registrado: {observer-uni}")
	
	def unregister(self, observer_uri):
		if observer_uri in self.observers:
			self.observers.remove(observer_uri)
			print(f"Observador {observer_uri} ha sido eliminado")

	def notify_observers(self, message):
		print(f"Notificando a {len(self.observers)} observadores...")
		for uri in self.observers:
			observer = Pyro4.Proxy(uri)
			observer.update(message)

daemon = Pyro4.Daemon()
ns = Pyro4.locateNS()
uri = daemon.register(Observable)
ns.register("example.observable", uri)

print("Servidor esta listo y esperando")
daemon.requestLoop()
