app_name = "Roboshop"
environment = "dev"
replicas = 3
cpu_limit = 1.5
is_deployed = True

servers = ["app01", "app02", "app03"]

config = {
    "app": app_name,
    "env": environment,
    "replicas": replicas
}

# print("MyApp:", app_name)
# print("Environment:", environment)
# print("Servers:", servers)
# print("Configuration:", config)


print(type(app_name))
print(type(replicas))
print(type(cpu_limit))
print(type(is_deployed))