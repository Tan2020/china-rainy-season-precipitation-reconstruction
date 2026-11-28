
#!/usr/bin/python
# -*- coding: utf-8 -*
import numpy as np
import os
import codecs
from sklearn.metrics import mean_squared_error
from math import sqrt
from sklearn import metrics
import tensorflow as tf
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from matplotlib import rc
import numpy
from numpy import array
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import LSTM, Dropout
import os
from tensorflow.keras.models import Sequential, load_model
from sklearn.preprocessing import MinMaxScaler
from pandas import DataFrame
from numpy import hstack
from matplotlib import rcParams
canshu =  pd.read_excel(r"......\model_canshu.xls")
for i in canshu['canshu'][:]:
    if isinstance(i, str):
        name = str(i)
        if i[:4] in ['乌鲁木齐', '齐齐哈尔', '呼和浩特']:
            year = int(i[5]) - 1
            zhandian = str(i[:4])
        elif i[:3] in ['哈尔滨', '石家庄']:
            year = int(i[4]) - 1
            zhandian = str(i[:3])
        else:
            year = int(i[3]) - 1
            zhandian = str(i[:2])
    ts  = int(year+1)
    n_steps_in,n_steps_out,n_features = ts,1,1
    print(zhandian,year,ts)
    #切割训练和
    start1,end1,start2,end2 = 0,47+year,47+year,67+year    
    #旱涝数据1956-2022
    data_hanklao = pd.read_excel(r"......\hanlao_model_xun.xls",sheet_name='Sheet1')
    dara_hl = data_hanklao[f'{zhandian}'][486-year:553]
    #降水数据
    data_pre = pd.read_excel(r"......\pre_model_xun.xls",sheet_name='Sheet1')
    data_p = data_pre[f'{zhandian}'][:67]
    c =  np.array([None for x in range(year)])
    data_p_new = np.concatenate([c,data_p],axis=0)
    #训练期
    a = np.array(dara_hl).reshape(len(dara_hl),1)#旱涝数据
    b = np.array(data_p_new).reshape(len(data_p_new),1)#目标值
    #归一化变量-训练期
    scaler1 = MinMaxScaler(feature_range=(-1, 1))
    a = scaler1.fit_transform(a)
    #归一化目标值-训练期
    scaler_1 = MinMaxScaler(feature_range=(0, 1))
    b = scaler_1.fit_transform(b)
    dataset = hstack((a,b))
    def split_sequences(sequences, n_steps_in, n_steps_out):
        X, y = list(), list()
        for i in range(len(sequences)):
            end_ix = i + n_steps_in
            out_end_ix = end_ix + n_steps_out-1#进行了简单的处理
            if out_end_ix > len(sequences):
                break
            seq_x, seq_y = sequences[i:end_ix, :-1], sequences[out_end_ix-n_steps_out:out_end_ix, -1]
            X.append(seq_x)
            y.append(seq_y)
        return array(X,dtype=object), array(y,dtype=object)
    trainX, trainY = split_sequences(dataset[start1:end1,:], n_steps_in,n_steps_out)
    trainX = np.reshape(trainX, (trainX.shape[0], trainX.shape[1], n_features))
    from tensorflow.keras import backend as K #转换为张量
    trainX = K.cast_to_floatx(trainX)
    trainY = K.cast_to_floatx(trainY)
    print(dataset.shape)
    #率定期
    testX, testY = split_sequences(dataset[start2-year:end2,:], n_steps_in,n_steps_out)
    testX = np.reshape(testX, (testX.shape[0], testX.shape[1], n_features))
    from tensorflow.keras import backend as K #转换为张量
    testX = K.cast_to_floatx(testX)
    testY = K.cast_to_floatx(testY)
    #判断有没有网络文件，路径可以自己定义
    model = load_model(f"....../{name}model.h5") 
    trainPredict   = model.predict(trainX)
    testPredict    = model.predict(testX)
    trainPredict   = scaler_1.inverse_transform(trainPredict)
    trainY         = scaler_1.inverse_transform(trainY)
    testPredict    = scaler_1.inverse_transform(testPredict)
    testY          = scaler_1.inverse_transform(testY)
    def NSE(yt, yp):
        a = tf.reduce_sum(tf.square(yt - yp))
        b = tf.reduce_sum(tf.square(yt - tf.reduce_mean(yt)))
        return 1 - a / b
    print("train")
    print(NSE(trainY, trainPredict))
    print("test")
    print(NSE(testY, testPredict)) 
    trainY1 = trainY.reshape(len(trainY))
    trainPredict1 = trainPredict.reshape(len(trainPredict))
    print(np.corrcoef(trainY1, trainPredict1)[1,0])    
    testY1 = testY.reshape(len(testY))
    testPredict1 = testPredict.reshape(len(testPredict))
    print(np.corrcoef(testY1, testPredict1)[1,0])   
#——————————————————————————————————————————————————————————
    data_hanklao = pd.read_excel(r"......\hanlao_model_xun.xls",sheet_name='Sheet1')
    stations_1470_2022 = ['兰州', '银川', '平凉', '天水', '榆林', '延安', '西安', '太原', '临汾', '洛阳', '郑州',
        '菏泽', '济南', '大同', '长治', '北京', '天津', '唐山', '保定', '沧州', '石家庄', '安阳',
        '德州', '邯郸', '信阳', '莱阳', '临沂', '徐州', '阜阳', '蚌埠', '贵阳', '昆明', '汉中',
        '安康', '郧县', '宜昌', '江陵', '武汉', '岳阳', '沅陵', '长沙', '邵州', '南京', '苏州',
        '上海', '合肥', '安庆', '杭州', '宁波', '金华', '温州', '九江', '南昌', '上饶', '吉安',
        '赣州', '南阳', '大理', '建阳', '福州', '漳州', '郴州', '韶关', '广州', '桂林', '柳州',
        '南宁', '兴仁']
    stations_1600_2022 = ['毕节']
    stations_1650_2022 = ['汕头', '湛江']
    stations_1750_2022 = ['张掖', '西宁', '哈尔滨', '长春', '开原', '沈阳', '呼和浩特', '铜仁', '百色']
    stations_1800_2022 = ['广元', '成都', '重庆', '西昌']
    stations_1900_2022 = ['齐齐哈尔', '丹东', '大连', '康定']
    stations_1941_2022 = ['乌鲁木齐']
    stations_1955_2022 = ['黑河', '昌都', '拉萨']
    
    if zhandian in stations_1470_2022:
        dara_hl = data_hanklao[f'{zhandian}'][0:486 + 1]
        start_ss = 1470
    elif zhandian in stations_1600_2022:
        dara_hl = data_hanklao[f'{zhandian}'][130-8:486 + 1]
        start_ss = 1600-8
    elif zhandian in stations_1650_2022:
        dara_hl = data_hanklao[f'{zhandian}'][180-8:486 + 1]
        start_ss = 1650-8
    elif zhandian in stations_1750_2022:
        dara_hl = data_hanklao[f'{zhandian}'][280-8:486 + 1]
        start_ss = 1750-8
    elif zhandian in stations_1800_2022:
        dara_hl = data_hanklao[f'{zhandian}'][330-8:486 + 1]
        start_ss = 1800-8
    elif zhandian in stations_1900_2022:
        dara_hl = data_hanklao[f'{zhandian}'][430-8:486 + 1]
        start_ss = 1900-8
    elif zhandian in stations_1941_2022:
        dara_hl = data_hanklao[f'{zhandian}'][471-8:486 + 1]
        start_ss = 1941-8
    elif zhandian in stations_1955_2022:
        dara_hl = data_hanklao[f'{zhandian}'][485-8:486 + 1]
        start_ss = 1955-8
    else:
        print(f"未找到站点 {zhandian} 对应的时间范围信息")    
    
    ts  = int(year+1)
    n_steps_in,n_steps_out,n_features = ts,1,1
    a = dara_hl
    a = np.array(a).reshape(len(a),1)
    scaler1 = MinMaxScaler(feature_range=(-1, 1))
    a = scaler1.fit_transform(a)
    print(a.shape)
    def create_dataset(dataset, n_steps_in, n_steps_out):
        X,  = list(), 
        for i in range(len(dataset)):
            end_ix = i + n_steps_in
            out_end_ix = end_ix + n_steps_out-1
            if out_end_ix > len(dataset):
                break
            data_x = dataset[i:end_ix]
            X.append(data_x)
        return array(X)
    trainX = create_dataset(a, n_steps_in,n_steps_out)
    trainX = np.reshape(trainX, (trainX.shape[0], trainX.shape[1], n_features))
    from tensorflow.keras import backend as K 
    trainX = K.cast_to_floatx(trainX)
    from tensorflow.keras.models import load_model
    model = load_model(f"....../{name}model.h5") 
    Predict = model.predict(trainX,verbose=2)
    trainPredict = scaler_1.inverse_transform(Predict)
    start,end,step=start_ss+int(year),1956+1,1
    text = pd.DataFrame(data=trainPredict,columns=['Predict'],index=np.arange(start,end,step))
    full_index = pd.Index(np.arange(1470, 1956+1, 1), name='Year')

    text_reindexed = text.reindex(full_index, fill_value=np.nan)
    text1 = pd.DataFrame(data=text_reindexed,columns=['Predict'],index=full_index)
    text1.to_csv(f'....../{name}_predict.csv')  
    import gc
    K.clear_session()
    del model
    del trainPredict
    del testPredict
    gc.collect()    