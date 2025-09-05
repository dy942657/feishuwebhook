import psycogreen.gevent


psycogreen.gevent.patch_psycopg()

bind = "0.0.0.0:8888"
backlog = 1000
workers = 4
worker_class = "gevent"
worker_connections = 100
keepalive = 60
timeout = 60
graceful_timeout = 60
max_requests = 3000
max_requests_jitter = 1000
