import telnetlib
import time

for x in range(1,3):
    host = '172.16.0.' + str(x)
    print =( host )
    connect=telnetlib.Telnet(host)
    connect.write(('tunal\n').encode())
    connect.write(('123456\n').encode())
    connect.write(('conf t\n').encode())
    connect.write(('int fa0/1\n').encode())
    connect.write(('no shutdown\n').encode())
    connect.write(('description Port To Internet\n').encode())
    connect.write(('end\n').encode())
    connect.write(('write\n').encode())
    time.sleep(1)
