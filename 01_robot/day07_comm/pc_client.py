import socket
import sys

ROBOT_IP = "192.168.1.100"  # 두산 협동로봇 고정 IP
ROBOT_PORT = 20002
TIMEOUT_S = 5.0  # 연결 및 일반 응답/첫 응답 대기 (이 시간 안에 응답이 없으면 타임아웃)
JOB_TIMEOUT_S = 30.0  # RUNNING: 수신 후 DONE:/ERR:/BUSY: 대기 (실제 작업 실행 시간 고려)


def send_command(client: socket.socket, user_cmd: str) -> str:
    """명령을 보내고, 개행(\n) 단위로 응답을 해석한다."""
    client.sendall((user_cmd + "\n").encode("utf-8"))
    buffer = ""
    try:
        while True:
            try:
                chunk = client.recv(1024).decode("utf-8")
            except socket.timeout:
                print("[타임아웃] 응답이 없습니다. 성공으로 가정하지 말고 상태를 확인하세요.")
                print("           모션 명령은 자동으로 다시 보내지 않습니다. 강사 확인 후 재개하세요.")
                return "TIMEOUT"

            if not chunk:
                print("[연결 끊김] 로봇 서버가 연결을 닫았습니다.")
                return "DISCONNECTED"

            buffer += chunk
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                resp = line.strip()
                if not resp:
                    continue
                print(f"[로봇 응답]: {resp}")
                if resp.startswith("RUNNING"):
                    client.settimeout(JOB_TIMEOUT_S)  # 작업 실행 중에는 DONE까지 더 오래 기다린다
                    continue  # DONE 또는 ERR이 올 때까지 계속 기다린다
                if resp.startswith("DONE"):
                    return "DONE"
                if resp.startswith("ERR") or resp.startswith("BUSY"):
                    return resp          # 오류·BUSY(실행 안 됨) — 성공 아님, 자동 재시도 금지
                if resp.startswith("STATE"):
                    return resp          # STATUS 조회 응답: STATE:IDLE / STATE:BUSY / STATE:ERROR
                if resp == "BYE":
                    return "BYE"
                return resp
    finally:
        client.settimeout(TIMEOUT_S)  # 다음 명령은 다시 일반 대기 시간으로 복원


def main() -> None:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(TIMEOUT_S)
    try:
        client.connect((ROBOT_IP, ROBOT_PORT))
    except (socket.timeout, ConnectionRefusedError, OSError) as exc:
        print(f"연결 실패: {exc}")
        print("확인 순서: 로봇 서버 실행 → IP/포트 → 방화벽 제한 허용")
        client.close()
        sys.exit(1)

    print(f"두산 협동로봇({ROBOT_IP}:{ROBOT_PORT}) 연결 성공!")
    try:
        while True:
            user_cmd = input("전송할 명령 입력 (JOB_1 / JOB_2 / JOB_3 / STATUS / EXIT): ").strip()
            if not user_cmd:
                continue
            result = send_command(client, user_cmd)
            if result in ("TIMEOUT", "DISCONNECTED"):
                print("오류 상황을 기록하고 연결을 종료합니다. 모션 명령 자동 재시도 금지.")
                break
            if user_cmd == "EXIT":
                break
    finally:
        client.close()


if __name__ == "__main__":
    main()
