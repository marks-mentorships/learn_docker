# Exercise: Clean up only what is yours
#
# You share this Docker with your other projects. Remove old test runs, and
# nothing else.
#
# setup.sh makes four stopped containers. Three have the label dlearn.job=nightly.
# The fourth, dlearn-monthly, must survive.
#
# 1. Run:  bash setup.sh
# 2. Replace ____ with a filter for that label. First run only the inner part,
#    without -q, to see what it would remove:
#      docker ps -a --filter "..."
#    Do you see a name that does not start with dlearn-night? Then the filter is
#    wrong. Do not run the file yet.
# 3. Run this file:  bash run.sh      Then press v.

docker rm $(docker ps -aq --filter "____")
