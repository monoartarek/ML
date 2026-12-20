
from dnslib import *
from dnslib.server import *

# Create DNS Resolver
class MyResolver(BaseResolver):

    def resolve(self, request, handler):
        reply = request.reply()

        domain = str(request.q.qname)

        if domain == "csebatcheight1019.com.":
            reply.add_answer(
                RR(
                    request.q.qname,
                    QTYPE.A,
                    rdata=A("192.168.1.10"),
                    ttl=60
                )
            )

        return reply


# Start DNS Server
resolver = MyResolver()

server = DNSServer(
    resolver,
    address="127.0.0.1",
    port=5353
)

print("DNS Server is Running...")

server.start()
