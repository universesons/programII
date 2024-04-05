import messager from './index'

//文章阅读模式
export const postUrlTextMessage = (url,content,qType,model) => {
    let headers = {
        
    }
    let data = {
        url:url,
        content:content,
        qType:qType,
        model:model
    }
    return messager.post(`postText`,data,{headers: headers})
        .then(response => {
            console.log(response)
            alert("题目已经生成，点击查看题目"+response.data)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

//b站视频模式
export const postUrlVideoMessage = (url,startTime,endTime,qType,model) => {
    let headers = {

    }
    let data = {
        url:url,
        startTime:startTime,
        endTime:endTime,
        qType:qType,
        model:model
    }
    return messager.post(`postVideo`,data,{headers:headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

export const postImgMessage = (formData) => {
    let headers = {
        'Content-Type': 'multipart/form-data'
    }
    return messager.post(`postImg`, formData, {headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}
// 发送原内容先收到预生成题目
export const PregenerateProblems = (url,content,qType,model) => {
    let headers = {
        
    }
    let data = {
        url:url,
        content:content,
        qType:qType,
        model:model
    }
    return messager.post(`pregenerateProblems`,data,{headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

// 把预生成题目，题目生成位置，url等信息存进去
export const recordQuestion = (url,position,readMode,qId,qType,qStem,qAnswer,qAnalysis) => {
    let headers = {

    }
    let data = {
        url:url,
        position:position,
        readMode:readMode,
        qId:qId,
        qType:qType,
        qStem:qStem,
        qAnswer:qAnswer,
        qAnalysis:qAnalysis
    }
    return messager.post(`recordQuestion`,data,{headers:headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}


// 调取题目，测试用
export const qTest = (id) => {
    let headers = {

    }
    let data = {
        id:id,
    }
    return messager.get(`qTest`,{ params: data, headers: headers })
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}
// 测试用函数
export const qpreInstallTest = (id) => {
    let headers = {

    }
    let data = {
        id:id,
    }
    return messager.get(`qpreInstallTest`,{ params: data, headers: headers })
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

// 小助手交谈函数
export const chatWithModel = (content,model) => {
    let headers = {

    }
    let data = {
        content:content,
        model:model
    }
    return messager.post(`chatWithModel`,data,{headers:headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

// 检测当前页面的url是否被标记过，返回题目数量
export const isMarkedUrl = (url) => {
    let headers = {

    }
    let data = {
        url:url,
    }
    return messager.post(`detectPage`,data,{headers:headers})
        .then(response => {
            // console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

// 返回预生成题目
export const getPreInstallQuestions = (url) => {
    let headers = {

    }
    let data = {
        url:url,
    }
    return messager.get(`getPreinstall`, { params: data, headers: headers })
        .then(response => {
            // console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}


export const postUrl = (url,qNum) => {
    let headers = {

    }
    let data = {
        url:url,
        qNum:qNum
    }
    return messager.post(`postUrl`,data,{headers:headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}


//发送：content.questionId，考虑到题目生成质量参差不齐，可能需要多次生成题目
// 返回：字典，包含以下键值对
// | type | 问题类型 | int |
// | stem | 题干 | String |
// | answer | 问题答案 | String |
// | analysis | 问题解析 | String |
export const getTextMessage = (id=-1) => {
    return messager.get(`getText/${id}`)
        .then(response => {
            console.log(response.content)
            // return JSON.parse(response.content)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

export const getTextMessage_pre = (id=-1) => {
    return messager.get(`getText_pre/${id}`)
        .then(response => {
            console.log(response.content)
            // return JSON.parse(response.content)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

//get行为
//发送:url
//返回:一个列表，包含多个字典，每个字典包含以下键值对
// | number | 问题标号 | int |
// | type | 问题类型 | int |
// | stem | 题干 | String |
// | answer | 问题答案 | String |
// | analysis | 问题解析 | String |
// | pageid | 页面的id | int | 
// | position | 页面的标记位置 | int | 
export const listQuestionInUrl = (url) => {
    return messager.get(`listQuestionInUrl/${url}`)
        .then(response => {
            console.log(response.content)
            return response.content
        })
        .catch(error => {
            console.log(error)
        })
}

//get行为（获取记录过的题目）
//发送:pageNumber.currentPosition
// | url | 网页 | String |
//返回:一个字典，包含
// | get |  页面的标记位置 | float |
// | pageNumber.questionNumber | 问题编号 | int |
// | questionType | 问题类型 | int |
// | questionStem | 题干 | String |
// | questionAnswer | 问题答案 | String |
// | questionAnalysis | 问题解析 | String |
export const getQuestion = (url, position) => {
    return messager.get(`getQuestion/${url}/${position}`)
        .then(response => {
            console.log(response.content)
            // return response.content
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}


//post行为，用于将chat页面的用户信息发送至模型并且调取模型
//发送:userContent
// | userContent | 用户聊天内容 | String |
//返回:modelContent
// | modelContent | 模型回复消息 | String |
export const postChatContent = (userContent) => {
    return messager.post(`chatContent/${userContent}`)
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

//post行为，用于将chat页面的用户信息发送至模型并且调取模型
//发送:object
// | startTime | 开启时间 | String |
// | endTime | 结束时间 | String |
// | qtype | 题目种类 | int |
//返回:题目id
export const postVideoRange = (startTime,endTime,qType) => {
    return messager.post(`videoRange/${startTime}/${endTime}/${qType}`)
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

//post行为，用于获取指定历史记录页数和每页数量的历史记录
//发送:object
// | page | 页码 | int |
// | pageCap | 页面容量 | int |
//返回: 一个列表，包含多个字典，每个字典包含一条历史记录
// | id | 问题编号 | int |
// | type | 问题类型 | int |
// | stem | 题干 | String |
export const getHistory = (page, pageCap=5) => {
    let headers = {
        
    }
    let data = {
        page:page,
        pageCap:pageCap
    }
    return messager.post(`getHistoryInPage`,data,{headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

// 把写的代码发送到后端让运行
export const postPyCode = (pyCode) => {
    let headers = {
        
    }
    let data = {
        pyCode:pyCode
    }
    return messager.post(`getPyCode`,data,{headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}
// 主观题发送答案的函数
export const postAnswer_GLM = (stem,inputs,goldReference) => {
    let headers = {
        
    }
    let data = {
        stem:stem,
        inputs:inputs,
        goldReference:goldReference
    }
    return messager.post(`postInputsGLM`,data,{headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}

export const rating = (id,rate) => {
    let headers = {
        
    }
    let data = {
        rate:rate,
        id:id
    }
    return messager.post(`rating`,data,{headers: headers})
        .then(response => {
            console.log(response)
            return response.data
        })
        .catch(error => {
            console.log(error)
        })
}