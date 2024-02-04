import messager from './index'


//发送:用户选取内容content
//返回：一个obeject，包含发送内容对应id和状态码（不用判断是否重复）
//注意，用户选取的内容经过模型处理后生成的题目要保存在同一张表里，也就是说，post是增删改操作，get是查操作
export const postTextMessage = (content) => {
    return messager.post(`post/${content}`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
}

//发送：content.questionId，考虑到题目生成质量参差不齐，可能需要多次生成题目
// 返回：content经过模型生成的题目的object，包含以下成员
// | questionType | 问题类型 | int | -1 | 是    |
// | questionStem | 题干 | String | null | 是    |
// | questionAnswer | 问题答案 | String | null | 是    |
// | questionAnalysis | 问题解析 | String | null | 是    |
export const getTextMessage = (id=-1) => {
    return messager.get(`${id}`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
}


//markUrl和isMarkedUrl可以在一张表里进行，前者增删改，后者查
//post行为
//发送:currentUrl
//返回:状态码或者id（是否成功，注意重复情况处理）
export const markUrl = (currentUrl) => {
    return messager.post(`我不知道写啥，你看一下，怎么能让这两个操作在一张表里进行`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
};

//get行为
//发送:url
//返回:一个object，包含
// | isMarkedUrl |  是否是标记过的Url | bool | false | 是    |
// | pageNumber |  页面编号 | int | -1 | 是    |
// | questionNumbers |  生成题目数量 | int | -1 | 是    |
// | scrollbarPositions| scrollbar位置 | list[float] | null | 
export const isMarkedUrl = (url) => {
    return messager.get(`我不知道写啥，你看一下，怎么能让这两个操作在一张表里进行`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
};

//以下两个是一类，post是增删改,get是查
//似乎pageNumber.xxxx可以使用字符串拼接的方式？
//post行为（记录题目）
//发送:一个object，包含
// | pageNumber.currentPosition |  页面的标记位置 | String/float | null/-1 | 是    |
// | pageNumber.questionNumber | 问题编号 | int | -1 | 是   |
// | questionType | 问题类型 | int | -1 | 是    |
// | questionStem | 题干 | String | null | 是    |
// | questionAnswer | 问题答案 | String | null | 是    |
// | questionAnalysis | 问题解析 | String | null | 是    |
//返回:状态码（是否成功，注意重复情况处理）
export const recordQuestion = (currentUrl) => {//形参你写
    return messager.post(`我不知道写啥，你看一下，怎么能让这两个操作在一张表里进行`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
};


//get行为（获取记录过的题目）
//发送:pageNumber.currentPosition
//返回:一个object，包含
// | pageNumber.questionNumber | 问题编号 | int | -1 | 是   |
// | questionType | 问题类型 | int | -1 | 是    |
// | questionStem | 题干 | String | null | 是    |
// | questionAnswer | 问题答案 | String | null | 是    |
// | questionAnalysis | 问题解析 | String | null | 是    |
export const getQuestion = (url) => {//形参你写
    return messager.get(`我不知道写啥，你看一下，怎么能让这两个操作在一张表里进行`)
        .then(response => {
            console.log(response.data);
            return response.data;
        })
        .catch(error => {
            console.log(error);
        });
};