# Exercise: Stop one, remove one, start one
#
# setup.sh makes three containers:
#   dlearn-keep     running
#   dlearn-old      running
#   dlearn-paused   created, never started
#
# 1. Run:  bash setup.sh
# 2. Write docker commands below so that:
#      - dlearn-keep is stopped, but still exists
#      - dlearn-old is gone
#      - dlearn-paused is running (the same container, not a new one)
# 3. Run this file:  bash run.sh
# 4. Look:  docker ps -a --filter name=dlearn-      Then press v.
#
# Start over:  bash setup.sh
