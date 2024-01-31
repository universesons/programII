## 项目名称
> EduExtension-HIT

## 运行条件
> 目前还在开发中，这里列出当前配置  
* Vue3相关组件安装
* Django相关框架组件安装
* Python3.10
* LangChain相关组件安装

## 运行说明
> 当前只能以开发者模式运行
* 进入后端目录，运行`python manage.py runserver`
* 进入前端目录，运行`npm run serve`
* 浏览器访问`http://localhost:8080`
* 管理员账号：admin， 密码：0

## 技术架构
> Vue3 + Django + Python3.10

## 开发者
> 当前仓库下所有人员

## 接口文档

-----
- 发送字符串消息 **postTextMessage**

请求地址：`/TextMessage`  
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| content |  发送内容 | String | null | 是    |

返回参数：
| 字段       | 说明     | 类型     |
|----------|--------|--------|
| accepted | 是否接收成功 | Bool   |

----  

- 查询字符串消息  **getTextMessage**
请求地址：`/TextMessage`  
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| id    | 序号   | Number  | 无    | 否    |  

返回参数：
| 字段       | 说明     | 类型     |
|----------|--------|--------|
| content | 查询结果 | String   |

----  

- 删除字符串消息  **deleteTextMessage**
请求地址：`/TextMessage`  
请求参数

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| id    | 序号   | Number  | 无   | 是    |

返回参数：
| 字段       | 说明     | 类型     |
|----------|--------|--------|
| accepted | 是否删除成功 | Bool   |
----  

- 发送操作数

请求地址：`/Operand`  

----  

- 发送prompt

请求地址：`/api/Operand`  
  
简要说一下以下过程：
---
首先在页面的生命周期内发送当前页面url至数据库，检查当前页面url是否被标记过。若为是，则返回是与本页标记的题目数量（设为n）与n个scrollbar位置，然后前端检测到页面运行到每个scrollbar位置后向页面发送scrollbar位置请求，返回设定好的题目类型与题目答案本身
- 发送字符串消息 **currentUrl**

请求地址： 
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| currentUrl |  当前页面Url | String | null | 是    |

---
- 接收字符串消息 **isMarkedUrl**

请求地址： 
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| isMarkedUrl |  是否是标记过的Url | bool | false | 是    |
| pageNumber |  页面编号 | int | -1 | 是    |
| questionNumbers |  生成题目数量 | int | -1 | 是    |
| scrollbarPositions| scrollbar位置 | list[float] | null | 是    |

---
- 发送字符串消息 **pageNumber.currentPosition**

请求地址： 
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| pageNumber.currentPosition |  页面的标记位置 | String/float | null/-1 | 是    |

---
- 接收字符串消息 **pageNumber.currentPosition**

请求地址： 
请求参数：  

| 字段      | 说明    | 类型     | 默认值  | 是否必填 |
|---------|-------|--------|------|------|
| pageNumber.questionNumber | 问题编号 | int | -1 | 是   |
| questionType | 问题类型 | int | -1 | 是    |
| questionStem | 题干 | String | null | 是    |
| questionAnswer | 问题答案 | String | null | 是    |
| questionAnalysis | 问题解析 | String | null | 是    |

---