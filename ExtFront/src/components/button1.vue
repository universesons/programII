<script setup>

import { ref } from 'vue';
const props = defineProps({
    iconClass:{
        type:String
    },
    buttontext:{
        type:String,
        required:true
    }
});
    const btnStyle = ref({
        backgroundColor:'rgb(240,240,240)'
    });
    const handleMouseOver=()=>{
        btnStyle.value.backgroundColor='rgb(220,220,220)';
    };
    const handleMouseLeave=()=>{
        btnStyle.value.backgroundColor='rgb(240,240,240)';
    };

</script>
<template>
    <button @mouseover="handleMouseOver" @mouseleave="handleMouseLeave" :style="btnStyle"><i :class="iconClass" style="margin-right: 5px;"></i>{{buttontext}}</button>
</template>

<style scoped>
button {  
  padding: 10px 20px;  
  font-size: 16px;  
  border: none;  
  cursor: pointer;  
  border-radius: 5px;
  transition: background-color 0.3s ease;
}  
.bi{
    font-size: larger;
    margin-left: -5px;
    color: #029a07;
}
</style>