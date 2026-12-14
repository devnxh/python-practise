#TCP proxy
import sys
import socket
import threading 

#hexfilter The program goes through numerical values from 0 to 255. If the character satisfies the book's length check, it keeps the character. Otherwise, it replaces it with a dot.
#chr Converts a numerical value into its corresponding character.
#repr Returns a string representation of an object, including representations of special characters.
HEX_FILTER=''.join([(len(repr(chr(i))) ==3) and chr(i) or '.' for i in range(256)])

#hexdump function will output packet details with both their hexadecimal value and ASCII characters.
def hexdump (src,length=16, show=True):
    if isinstance(src,bytes):#2 we make sure we have string
        src= src.decode()

    results=list()
    for i in range(0,len(src),length):
        word= str(src[i:i+length])#3 put a peice of string to dump and put it into the word variable

        printable =word.translate(HEX_FILTER)#4 translate function to substitute the string representation of each character for the corresponding character in the raw string.
        
        #ord Does the opposite of chr().
        hexa=' '. join ([f'{ord(c):02x}' for c in word])
        hexwidth=length*3
        results.append(f'{i:04x} {hexa:<{hexwidth}} {printable}')#5 

    if show:
        for line in results:
            print(line)
    else:
        return results

def receive_from(connection):
    buffer =b""
    connection.settimeout(5)
    try:
        while True:
            data= connection.recv(4096)
            if not data:
                break
            buffer += data
    except Exception as e:
        pass
    return buffer

def request_handler(buffer):
    #perform packet modification
    return buffer

def response_handler(buffer):
    #perform packet modification
    return buffer


def proxy_handler(client_socket, remote_host, remote_port, receive_first):
    remote_socket= socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    remote_socket.connect((remote_host, remote_port))

    if receive_first:
        remote_buffer= receive_from(remote_socket)
        hexdump(remote_buffer)

        remote_buffer =response_handler(remote_buffer)
        if len(remote_buffer)
            print("[<==] Sending %d bytes to localhost."%len(remote_buffer))

        while True:
            local_buffer= receive_from(client_socket)
            if len(local_buffer):
                line = "[==>]Received %d bytes from localhost." % len(local_buffer)
                print(line)
                hexdump(local_buffer)

                local_buffer=request_handler(local_buffer)
                remote_socket.send(local_buffer)
                print("[==>]Sent to Remote.")

            remote_buffer= receive_from(remote_socket)
            if len(remote_buffer):
                print("[<==]Received %d bytes from remote."%len(remote_buffer))
                hexdump(remote_buffer)

                remote_buffer= response_handler(remote_buffer)
                client_socket.send(remote_buffer)
                print("[<==] Sent to localhost")

            if not len(local_buffer) or not len(remote_buffer):
                client_socket.close()
                remote_socket.close()
                print("[*]No more data.Closing connections.")
                break