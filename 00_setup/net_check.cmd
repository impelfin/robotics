# net_check.ps1 — 교육장 네트워크 점검 (설정 변경 없음, 읽기 전용)
Write-Host "== 1. IP 구성 =="
Get-NetIPConfiguration
ipconfig /all

Write-Host "`n== 2. 라우팅 =="
route print

Write-Host "`n== 3. 로봇/그리퍼 응답 =="
ping -n 3 192.168.1.100
ping -n 3 192.168.1.1

Write-Host "`n== 4. ARP =="
arp -a

Write-Host "`n== 5. 소켓 포트 예시 확인 (승인 후 실습 서버가 열린 상태에서만) =="
# 20002는 교육용 사용자 소켓 예시이며 DART 기본 포트가 아니다.
# Test-NetConnection 192.168.1.100 -Port 20002
