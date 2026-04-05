async function getData() {
    const response = await fetch("http://127.0.0.1:5000/api");
    const data = await response.json();
    alert(data.message);
}