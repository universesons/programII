import axiosInstance from './index'

const axios = axiosInstance

export const getTextMessage = (id) => {
    axios.get(`http://localhost:8000/TextMessage/${id}/`)
        .then(response => {
            console.log(response.data);
            return response.data.content;
        })
        .catch(error => {
            console.log(error);
        });
}

export const postTextMessage = (content) => {
    return axios.post(`http://localhost:8000/TextMessage/`, {'content': content})
}

export const deleteTextMessage = (id) => {
    return axios.delete(`http://localhost:8000/TextMessage/${id}/`)
}