#coding:utf-8
__author__ = "ila"
from django.db import models

from .model import BaseModel

from datetime import datetime



class yonghu(BaseModel):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='zhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='zhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    zhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='账号' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    xingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='姓名' )
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    '''
    zhanghao=VARCHAR
    mima=VARCHAR
    xingming=VARCHAR
    xingbie=VARCHAR
    shouji=VARCHAR
    touxiang=Text
    '''
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'
class saishixinxi(BaseModel):
    __doc__ = u'''saishixinxi'''
    __tablename__ = 'saishixinxi'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    bsbh=models.CharField ( max_length=255, null=True, unique=False, verbose_name='比赛编号' )
    xs1=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1' )
    xs2=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2' )
    bsjxsj=models.DateTimeField  (  null=True, unique=False, verbose_name='比赛进行时间' )
    dqps=models.FloatField   (  null=True, unique=False, verbose_name='当前盘数' )
    dqpnjs=models.FloatField   (  null=True, unique=False, verbose_name='当前盘内局数' )
    dqjnfsbh=models.FloatField   (  null=True, unique=False, verbose_name='当前局内分数编号' )
    xs1ydps=models.FloatField   (  null=True, unique=False, verbose_name='选手1赢的盘数' )
    xs2ydps=models.FloatField   (  null=True, unique=False, verbose_name='选手2赢的盘数' )
    xs1ydjs=models.FloatField   (  null=True, unique=False, verbose_name='选手1赢的局数' )
    xs2ydjs=models.FloatField   (  null=True, unique=False, verbose_name='选手2赢的局数' )
    xs1dqjdf=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1当前局得分' )
    xs2dqjdf=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2当前局得分' )
    zfqxs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='在发球选手' )
    fqcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发球次数' )
    dfxs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='得分选手' )
    xs1bsdf=models.FloatField   (  null=True, unique=False, verbose_name='选手1比赛得分' )
    xs2bsdf=models.FloatField   (  null=True, unique=False, verbose_name='选手2比赛得分' )
    dqjhsxs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='当前局获胜选手' )
    set_victor=models.CharField ( max_length=255, null=True, unique=False, verbose_name='set_victor' )
    xs1fqdfcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1发球得分次数' )
    xs2fqdfcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2发球得分次数' )
    wj1zsqcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='玩家1制胜球次数' )
    wj2zsqcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='玩家2制胜球次数' )
    zsqlx=models.CharField ( max_length=255, null=True, unique=False, verbose_name='制胜球类型' )
    xs1lcfqsbcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1两次发球失败次数' )
    xs2lcfqsbcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2两次发球失败次数' )
    xs1fspxswcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1非受迫性失误次数' )
    xs2fspxswcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2非受迫性失误次数' )
    xs1swqcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1上网球次数' )
    xs2swqcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2上网球次数' )
    xs1swdfcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1上网得分次数' )
    xs2swdfcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2上网得分次数' )
    xs1pfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1破发点次数' )
    xs2pfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2破发点次数' )
    xs1cgpfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1成功破发的次数' )
    xs2cgpfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2成功破发的次数' )
    xs1wncgpfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1未能成功破发的次数' )
    xs2wncgpfdcs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2未能成功破发的次数' )
    xs1bszpddzjl=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1比赛中跑动的总距离' )
    xs2bszpddzjl=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2比赛中跑动的总距离' )
    dqfdhhs=models.CharField ( max_length=255, null=True, unique=False, verbose_name='当前分的回合数' )
    fqsd=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发球速度' )
    fqdkdwz=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发球的宽度位置' )
    fqdsdwz=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发球的深度位置' )
    hqdsdwz=models.CharField ( max_length=255, null=True, unique=False, verbose_name='回球的深度位置' )
    '''
    bsbh=VARCHAR
    xs1=VARCHAR
    xs2=VARCHAR
    bsjxsj=DateTime
    dqps=Float
    dqpnjs=Float
    dqjnfsbh=Float
    xs1ydps=Float
    xs2ydps=Float
    xs1ydjs=Float
    xs2ydjs=Float
    xs1dqjdf=VARCHAR
    xs2dqjdf=VARCHAR
    zfqxs=VARCHAR
    fqcs=VARCHAR
    dfxs=VARCHAR
    xs1bsdf=Float
    xs2bsdf=Float
    dqjhsxs=VARCHAR
    set_victor=VARCHAR
    xs1fqdfcs=VARCHAR
    xs2fqdfcs=VARCHAR
    wj1zsqcs=VARCHAR
    wj2zsqcs=VARCHAR
    zsqlx=VARCHAR
    xs1lcfqsbcs=VARCHAR
    xs2lcfqsbcs=VARCHAR
    xs1fspxswcs=VARCHAR
    xs2fspxswcs=VARCHAR
    xs1swqcs=VARCHAR
    xs2swqcs=VARCHAR
    xs1swdfcs=VARCHAR
    xs2swdfcs=VARCHAR
    xs1pfdcs=VARCHAR
    xs2pfdcs=VARCHAR
    xs1cgpfdcs=VARCHAR
    xs2cgpfdcs=VARCHAR
    xs1wncgpfdcs=VARCHAR
    xs2wncgpfdcs=VARCHAR
    xs1bszpddzjl=VARCHAR
    xs2bszpddzjl=VARCHAR
    dqfdhhs=VARCHAR
    fqsd=VARCHAR
    fqdkdwz=VARCHAR
    fqdsdwz=VARCHAR
    hqdsdwz=VARCHAR
    '''
    class Meta:
        db_table = 'saishixinxi'
        verbose_name = verbose_name_plural = '赛事信息'
class saishixinxiforecast(BaseModel):
    __doc__ = u'''saishixinxiforecast'''
    __tablename__ = 'saishixinxiforecast'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    bsjxsj=models.DateTimeField  (  null=True, unique=False, verbose_name='比赛进行时间' )
    xs1=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1' )
    xs2=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2' )
    dqps=models.FloatField   (  null=True, unique=False, verbose_name='当前盘数' )
    dqpnjs=models.FloatField   (  null=True, unique=False, verbose_name='当前盘内局数' )
    xs1ydjs=models.FloatField   (  null=True, unique=False, verbose_name='选手1赢的局数' )
    xs2ydjs=models.FloatField   (  null=True, unique=False, verbose_name='选手2赢的局数' )
    xs1dqjdf=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手1当前局得分' )
    xs2dqjdf=models.CharField ( max_length=255, null=True, unique=False, verbose_name='选手2当前局得分' )
    xs1bsdf=models.FloatField   (  null=True, unique=False, verbose_name='选手1比赛得分' )
    xs2bsdf=models.FloatField   (  null=True, unique=False, verbose_name='选手2比赛得分' )
    '''
    bsjxsj=DateTime
    xs1=VARCHAR
    xs2=VARCHAR
    dqps=Float
    dqpnjs=Float
    xs1ydjs=Float
    xs2ydjs=Float
    xs1dqjdf=VARCHAR
    xs2dqjdf=VARCHAR
    xs1bsdf=Float
    xs2bsdf=Float
    '''
    class Meta:
        db_table = 'saishixinxiforecast'
        verbose_name = verbose_name_plural = '赛事预测'
