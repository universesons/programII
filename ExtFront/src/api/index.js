import Axios from 'axios'

const messager = Axios.create({
    withCredentials: false,
    baseURL: 'http://127.0.0.1:8000/message/',
})

messager.interceptors.response.use(
    response => {
        return response
    },
    error => {
        return Promise.reject(error)
    }
)

export default messager