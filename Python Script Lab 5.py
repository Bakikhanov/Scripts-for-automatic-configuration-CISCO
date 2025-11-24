import telnetlib
import time
host='172.16.0.1'
connect=telnetlib.Telnet(host)
connect.write(('anar\n').encode())
connect.write(('estech\n').encode())
connect.write(('conf t\n').encode())
connect.write(('hostname Teze\n').encode())
connect.write(('int fa0/1\n').encode())
connect.write(('ip address 10.10.10.111 255.255.255.0\n').encode())
connect.write(('end\n').encode())
connect.write(('write\n').encode())
time.sleep(1)
