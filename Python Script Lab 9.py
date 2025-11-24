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
    time.sleep(2)
    chan.send('terminal length 0\n')
    time.sleep(1)
    chan.send('show run\n')
    time.sleep(1)
    result = chan.recv(5000).decode('utf-8')
    filename = str(host) + 'txt'
    file = open(filename,'w')
    file.write(result)
    file.close()
    print(result)
    time.sleep(2)
    client.close()
    print('-------End-----'+host+'---------')
