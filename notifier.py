import Pyro4

servidor_observable = Pyro4.Proxy("PYRONAME:example.observable")

mensaje = "Hello, Observers!"
print(f"Enviando orden al servidor para que notifique con el mensaje: '{mensaje}'")

servidor_observable.notify_observers(mensaje)
print("Orden enviada correctamente")
