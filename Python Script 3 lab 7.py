import paramiko
import time
user = 'ibrahim'
pass1 = '123456'
port = 22

cisco = ['172.16.0.1', '172.16.0.2']

for host in cisco:
    print('------Start---'+host+'------')
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(hostname=host, username=user, password=pass1, port=port)
    chan = client.invoke_shell()
    time.sleep(1)
    chan.send('conf t\n')
    chan.send('int fa 0/1\n')
    chan.send('no shut\n')
    chan.send('description To Internet\n')
    chan.send('end\n')
    chan.send('wr\n')
    time.sleep(1)
    client.close()
    print('-------End-----'+host+'---------')
