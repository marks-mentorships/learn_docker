# Exercise: Ask Docker three exact questions
#
# setup.sh starts dlearn-api with some settings. Print three of them.
#
# 1. Run:  bash setup.sh
# 2. See everything Docker knows:  docker inspect dlearn-api
#    Find the restart policy, the memory limit and the working folder.
# 3. Replace each ____ with the path to that value, for example
#      {{.State.Status}}
# 4. Run this file:  bash run.sh      Then press v.

docker inspect --format 'restart={{____}}' dlearn-api
docker inspect --format 'memory={{____}}' dlearn-api
docker inspect --format 'workdir={{____}}' dlearn-api
