import axiosInstance from './index'

const axios = axiosInstance

export const getAnswers = () => {return axios.get(`http://localhost:8000/api/messages/`)}

export const postAnswer = (answerIndex, answerContent) => {return axios.post(`http://localhost:8000/api/messages/`, {'index': answerIndex, 'content': answerContent})}

export const postContent = (answerContent)=>{
    return axios.post(
    `http://localhost:8000/api/messages/`, 
    {
    'content': answerContent
    }
     )
}