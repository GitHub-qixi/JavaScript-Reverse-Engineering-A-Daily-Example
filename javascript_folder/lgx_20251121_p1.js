
const axios = require('axios');

axios.get("https://getman.cn/echo")
 .then(response => {
     console.log(response.data);
 })
 .catch(error => {
     console.error('Error fetching data: ', error)
 })

