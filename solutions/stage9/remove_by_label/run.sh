docker rm $(docker ps -aq --filter "label=dlearn.job=nightly")
