# Exercise: Down, with and without the data
#
# setup.sh starts the same stack twice, as two projects:
#   dlearn-shop    you want its data next week
#   dlearn-trial   you are done with it, data too
#
# 1. Run:  bash setup.sh      Look:  docker compose ls
#    and:  docker volume ls --filter name=dlearn-
# 2. Below, write one docker compose command for each project. Use -p to choose
#    the project. Both projects lose their containers. Only dlearn-trial loses
#    its volume.
# 3. Run this file:  bash run.sh      Then press v.
