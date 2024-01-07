import socket
import threading
from _thread import *


client_sockets = []
# Lock 객체 생성 (스레드간 동기화 보장)
client_sockets_lock = threading.Lock()  

HOST_ = socket.gethostbyname(socket.gethostname())
PORT_ = 8000


# 새로운 클라이언트가 추가될 때마다 새로운 쓰레드 할당
def threaded(client_socket, client_address):
    print(">> Connected by : ", client_address[0], ':', client_address[1])

    # 클라이언트 연결이 끝어졌을 경우
    while True:
        try:
            # 클라이언트로부터 메시지 받음
            data = client_socket.recv(1024)

            if not data:
                print(">> Disconnected by " + client_address[0], ':', client_address[1])
                break

            print('클라이언트로부터 받은 메시지:', data.decode())

            # 클라이언트의 메시지를 다른 클라이언트에게도 전송
            for client in client_sockets:
                if client is not client_socket:
                    client.send(data)


        except ConnectionResetError as e:
            print(">> Disconnected by " + client_address[0], ':', client_address[1])
            break

    # Lock  획득
    with client_sockets_lock:
        if client_socket in client_sockets:
            client_sockets.remove(client_socket)
            print("남은 클라이언트 수: ", len(client_sockets))

    client_socket.close()



print(">> Server Start with: ip : ", HOST_)

# 서버 소켓 생성
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 서버 주소와 포트 바인딩 및 연결 대기
server_address = (HOST_, PORT_)
server_socket.bind(server_address)
server_socket.listen()



try:
    while True:
        try:
            print('>> Wait...')

            # 연결 수락
            client_socket, client_address = server_socket.accept()
            print('연결 수락됨:', client_address)

            #  Lock 획득
            with client_sockets_lock:
                # 클라이언트 소켓 정보 저장
                client_sockets.append(client_socket)
                start_new_thread(threaded, (client_socket, client_address))

            print("참여한 클라이언트 수 : ", len(client_sockets))

            # 클라이언트에 응답 전송
            response = '슬레이브로부터의 응답'
            client_socket.sendall(response.encode())

        # 사용자가 Ctrl+C를 누르면 발생하는 예외 처리
        except KeyboardInterrupt:  
            print("서버를 종료합니다.")
            for client_socket in client_sockets:
                client_socket.close() 
            server_socket.close() 
        

except Exception as e:
    print('에러 발생 : ', e)


finally:
    # 연결 종료
    server_socket.close()

