docker inspect --format 'restart={{.HostConfig.RestartPolicy.Name}}' dlearn-api
docker inspect --format 'memory={{.HostConfig.Memory}}' dlearn-api
docker inspect --format 'workdir={{.Config.WorkingDir}}' dlearn-api
