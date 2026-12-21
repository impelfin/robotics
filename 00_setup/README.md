# 00_setup — Day 1 설치·네트워크·조그 기록

| 파일 | 쓰임 |
| :--- | :--- |
| `install_record.md` | 설치 전 기록표 (로봇 모델·버전, DART-Platform·Studio, 그리퍼) |
| `net_check.ps1` | Windows PowerShell에서 실행하는 **읽기 전용** 네트워크 점검 (설정 변경 없음) |
| `jog_record.md` | 조그(Jog) 운전 기록 |

## 실행 (Windows PowerShell, 이 폴더에서)

```powershell
powershell -ExecutionPolicy Bypass -File .\net_check.ps1
```

1. 위 명령으로 IP 구성·라우팅·ping(`192.168.1.100`, `192.168.1.1`)·ARP 결과를 확인하고 캡처·저장합니다.
2. `install_record.md`, `jog_record.md`의 빈칸을 채워 기록합니다(편집기로 열기).
3. 방화벽 전체 해제 금지, 그리퍼 비밀번호는 캡처·기록하지 않습니다.
