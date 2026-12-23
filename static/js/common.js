
document.querySelector("#predictForm").addEventListener("submit", function(e){
    e.preventDefault()
    console.log("submit 이벤트 핸들러 동작학인")

    const formData = new FormData(this);
    const data = Object.fromEntries(formData)

    console.log(data)

    fetch('http://127.0.0.1:5001/predict', {
        method:"POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.querySelector("#result").value = data.predicted_height;
    })
    .catch(error=> {console.error(error)})
})