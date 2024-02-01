import messager from './index'

export const getTextMessage = (id=-1) => {
    messager.get(`${id}/`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
}

export const postTextMessage = (content) => {
    messager.post(`post/${content}/`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
}