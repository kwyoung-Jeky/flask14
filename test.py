import requests

url = "http://127.0.0.1:5001/predict"
response = requests.post(url,params={"father":180, "mother":165, "gender":"male"})

print("실제 요청 url :",response.url)
print("상태 코드 : ", response.status_code)
print("응답 길이 : ", len(response.text))
print("HTML 본문 : ", response.text[:])
