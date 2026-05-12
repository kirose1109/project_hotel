from tkinter import *
from tkinter import messagebox as msg
from csv import *
p=Tk()
p.state("zoomed")
p.title("Hotel")
tit_na=Label(p,text="WELCOME TO OUR HOTEL",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
tit_na.pack(fill=X)
f_ma=Frame(p,bg="Grey",height=800,width=1000)
f_ma.pack(fill=BOTH,padx=20,pady=20)

f_ma1=Frame(f_ma,bg="Light Grey",height=500,width=700)
f_ma1.place(x=380,y=100)

l=Label(f_ma1,text="USER NAME",font=("Time New Roman",18,"bold"),bg="Light Grey")
l.place(x=80,y=100)
e=Entry(f_ma1,font=("Time New Roman",18,"bold"))
e.place(x=350,y=100)

l1=Label(f_ma1,text="PASSWORD",font=("Time New Roman",18,"bold"),bg="Light Grey")
l1.place(x=80,y=200)
e1=Entry(f_ma1,font=("Time New Roman",18,"bold"),show="*")
e1.place(x=350,y=200)

def login():
    user_name=e.get()
    pwd_name=e1.get()
    plus=0
                
    with open("Form_user.csv",'r') as f3:            
        d1=DictReader(f3)
        for row in d1:
            if row["User Name"]==user_name and row["pwd"]==pwd_name:
                plus=plus+1
                break
            

    if plus==1:
        p3=Toplevel(p)
        p3.state("zoomed")
        p3.title("Veg or Non-Veg")
                
        tit_dom=Label(p3,text="VEGETARIAN / NON-VEGETARIAN",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
        tit_dom.pack(fill=X)

        f_dom=Frame(p3,bg="Grey",height=800,width=1000)
        f_dom.pack(fill=BOTH,padx=20,pady=20)

        f_dom1=Frame(f_dom,bg="Light Grey",height=500,width=700)
        f_dom1.place(x=380,y=100)
                
        c=IntVar()
        gd_dom=Radiobutton(f_dom1,text="VEGETARIAN",variable=c,value=1,font=("Time New Roman",18,"bold"))
        gd_dom.place(x=100,y=150)
        gd_dom1=Radiobutton(f_dom1,text="NON-VEGETARIAN",variable=c,value=2,font=("Time New Roman",18,"bold"))
        gd_dom1.place(x=100,y=250)
        
        def ok2():
            dom_int=c.get()
            if dom_int==0:
                
                msg.showerror("Error","Enter correct choice")
            elif dom_int==1:
                    #print("dom")
                p4=Toplevel(p3)
                p4.state("zoomed")
                p4.title("Vegetarian")
                dome=Label(p4,text="VEGETARIAN FOOD",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
                dome.pack(fill=X)

                dome_fr=Frame(p4,bg="Grey",height=800,width=1000)
                dome_fr.pack(fill=BOTH,padx=20,pady=20)

                dome_fr1=Frame(dome_fr,bg="Light Grey",height=600,width=1200)
                dome_fr1.place(x=130,y=50)

                dosa=Label(dome_fr1,text="DOSA(50)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                dosa.place(x=80,y=100)
                int_var=IntVar()
                sp_do=Spinbox(dome_fr1,from_=0,to=31,font=("Time New Roman",15,"bold"),width=5,textvariable=int_var)
                sp_do.place(x=250,y=100)

                idly=Label(dome_fr1,text="IDLY(50)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                idly.place(x=80,y=200)
                int_var1=IntVar()
                sp_id=Spinbox(dome_fr1,from_=0,to=31,font=("Time New Roman",15,"bold"),width=5,textvariable=int_var1)
                sp_id.place(x=250,y=200)

                poori=Label(dome_fr1,text="POORI(50)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                poori.place(x=80,y=300)
                int_var2=IntVar()
                sp_po=Spinbox(dome_fr1,from_=0,to=31,font=("Time New Roman",15,"bold"),width=5,textvariable=int_var2)
                sp_po.place(x=250,y=300)

                pon=Label(dome_fr1,text="PONGAL(40)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                pon.place(x=80,y=400)
                int_var3=IntVar()
                sp_pon=Spinbox(dome_fr1,from_=0,to=31,font=("Time New Roman",15,"bold"),width=5,textvariable=int_var3)
                sp_pon.place(x=250,y=400)

                tot_amo=Label(dome_fr1,text="TOTEL AMOUNT",font=("Time New Roman",22,"bold"),bg="Light Grey")
                tot_amo.place(x=720,y=100)
                e_tot=Entry(dome_fr1,font=("Time New Roman",22,"bold"))
                e_tot.place(x=700,y=200)
                def check_tot():
                    tot_check=((int_var.get())*50+(int_var1.get())*50+(int_var2.get())*50+(int_var3.get())*40)
                            
                    if tot_check==0:
                        msg.showerror("Error","Invalid")
                    else:
                        e_tot.delete(0,END)
                        e_tot.insert(0,tot_check)

                che_dom=Button(dome_fr1,text="CHECK TOTEL",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=15,relief=RAISED,padx=2,pady=2,command=check_tot)
                che_dom.place(x=750,y=300)
                def ok_veg():
                    p6=Toplevel(p4)
                    p6.state("zoomed")
                    p6.title("payment")
                    pay=Label(p6,text="PAYMENT DETAILS",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
                    pay.pack(fill=X)

                    pay_fr=Frame(p6,bg="Grey",height=800,width=1000)
                    pay_fr.pack(fill=BOTH,padx=20,pady=20)

                    pay_fr1=Frame(pay_fr,bg="Light Grey",height=600,width=1200)
                    pay_fr1.place(x=130,y=50)

                    na=Label(pay_fr,text="NAME",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    na.place(x=250,y=150)
                    e_nam=Entry(pay_fr,font=("Time New Roman",18,"bold"))
                    e_nam.place(x=500,y=150)
                            

                    num=Label(pay_fr,text="PHONE",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    num.place(x=250,y=250)
                    e_num=Entry(pay_fr,font=("Time New Roman",18,"bold"))
                    e_num.place(x=500,y=250)
                            

                    ema_l1=Label(pay_fr,text="EMAIL",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    ema_l1.place(x=250,y=350)
                    e_ema=Entry(pay_fr,font=("Time New Roman",18,"bold"))
                    e_ema.place(x=500,y=350)

                    ema_tot=Label(pay_fr,text="TOTAL AMOUNT",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    ema_tot.place(x=250,y=450)
                    e_ema_tot=Entry(pay_fr,font=("Time New Roman",18,"bold"))
                    e_ema_tot.place(x=500,y=450)
                    e_ema_tot.insert(0,((int_var.get())*50+(int_var1.get())*50+(int_var2.get())*50+(int_var3.get())*40))

                    def pay_1():
                        msg.showinfo("Success","Successfully Ordered")
                        p3.destroy()
                        p4.destroy()
                        p6.destroy()
                    pay_dom=Button(pay_fr,text="PAY",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=pay_1)
                    pay_dom.place(x=900,y=200)

                    def cancel_p6():
                        p6.destroy()

                    pay1_dom=Button(pay_fr,text="CANCEL",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=cancel_p6)
                    pay1_dom.place(x=900,y=400)

                    with open("Form_details.csv",'r') as f5:            
                        d3=DictReader(f5)
                        for row in d3:
                            if row["Names"]==user_name:
                                e_nam.insert(0,row["Names"])
                                e_num.insert(0,row["Ph.No"])
                                e_ema.insert(0,row["Email"])
                

                che_dom=Button(dome_fr1,text="OK",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok_veg)
                che_dom.place(x=850,y=400)

                def back_veg():
                    p4.destroy()
                            

                che_dom=Button(dome_fr1,text="Back",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=back_veg)
                che_dom.place(x=650,y=400)
            else:
                #print("Inter")
                p5=Toplevel(p3)
                p5.state("zoomed")
                p5.title("Non-Vegetarian")

                dome=Label(p5,text="NON-VEGETARIAN FOOD",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
                dome.pack(fill=X)

                dome_fr2=Frame(p5,bg="Grey",height=800,width=1000)
                dome_fr2.pack(fill=BOTH,padx=20,pady=20)

                dome_fr3=Frame(dome_fr2,bg="Light Grey",height=600,width=1200)
                dome_fr3.place(x=130,y=50)

                mu_br=Label(dome_fr3,text="MUTTON BIRIYANI (300)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                mu_br.place(x=80,y=50)
                int1_var=IntVar()
                sp_mu=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int1_var)
                sp_mu.place(x=500,y=50)

                ch_br=Label(dome_fr3,text="CHICKEN BIRIYANI (150)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                ch_br.place(x=80,y=100)
                int2_var=IntVar()
                sp_ch=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int2_var)
                sp_ch.place(x=500,y=100)

                pa_ra=Label(dome_fr3,text="PAROTA (50)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                pa_ra.place(x=80,y=150)
                int3_var=IntVar()
                sp_paro=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int3_var)
                sp_paro.place(x=500,y=150)

                ch_65=Label(dome_fr3,text="CHICKEN 65 (100)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                ch_65.place(x=80,y=200)
                int4_var=IntVar()
                sp_ch_65=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int4_var)
                sp_ch_65.place(x=500,y=200)

                mu_gr=Label(dome_fr3,text="MUTTON GRAVY (200)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                mu_gr.place(x=80,y=250)
                int5_var=IntVar()
                sp_mu_gr=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int5_var)
                sp_mu_gr.place(x=500,y=250)

                ch_gr=Label(dome_fr3,text="CHICKEN GRAVY (200)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                ch_gr.place(x=80,y=300)
                int6_var=IntVar()
                sp_ch_gr=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int6_var)
                sp_ch_gr.place(x=500,y=300)

                prw_gr=Label(dome_fr3,text="PRAWN GRAVY (250)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                prw_gr.place(x=80,y=350)
                int7_var=IntVar()
                sp_prw_gr=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int7_var)
                sp_prw_gr.place(x=500,y=350)

                tan_gr=Label(dome_fr3,text="TANDOORI (400)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                tan_gr.place(x=80,y=400)
                int8_var=IntVar()
                sp_tan_gr=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int8_var)
                sp_tan_gr.place(x=500,y=400)

                gril_gr=Label(dome_fr3,text="GRILL CHICKEN (200)",font=("Time New Roman",18,"bold"),bg="Light Grey")
                gril_gr.place(x=80,y=450)
                int9_var=IntVar()
                sp_gril_gr=Spinbox(dome_fr3,from_=0,to=31,font=("Time New Roman",18,"bold"),width=5,textvariable=int9_var)
                sp_gril_gr.place(x=500,y=450)

                tot_amo1=Label(dome_fr3,text="TOTEL AMOUNT",font=("Time New Roman",22,"bold"),bg="Light Grey")
                tot_amo1.place(x=720,y=100)
                e_tot1=Entry(dome_fr3,font=("Time New Roman",22,"bold"))
                e_tot1.place(x=700,y=200)

                def check_tot1():
                    tot_check1=((int1_var.get())*300+(int2_var.get())*150+(int3_var.get())*50+(int4_var.get())*100+(int5_var.get())*200+(int6_var.get())*200+(int7_var.get())*250+(int8_var.get())*400+(int9_var.get())*200)
                    #print(tot_check)
                    if tot_check1==0:
                        msg.showerror("Error","Invalid")
                    else:
                        e_tot1.delete(0,END)
                        e_tot1.insert(0,tot_check1)

                che_dom=Button(dome_fr3,text="CHECK TOTEL",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=15,relief=RAISED,padx=2,pady=2,command=check_tot1)
                che_dom.place(x=750,y=300)
                
                def ok_veg1():
                    p7=Toplevel(p5)
                    p7.state("zoomed")
                    p7.title("payment")
                    pay1=Label(p7,text="PAYMENT DETAILS",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
                    pay1.pack(fill=X)

                    pay1_fr=Frame(p7,bg="Grey",height=800,width=1000)
                    pay1_fr.pack(fill=BOTH,padx=20,pady=20)

                    pay1_fr1=Frame(pay1_fr,bg="Light Grey",height=600,width=1200)
                    pay1_fr1.place(x=130,y=50)

                    na=Label(pay1_fr1,text="NAME",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    na.place(x=250,y=150)
                    e_nam=Entry(pay1_fr1,font=("Time New Roman",18,"bold"))
                    e_nam.place(x=500,y=150)
                            

                    num=Label(pay1_fr1,text="PHONE",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    num.place(x=250,y=250)
                    e_num=Entry(pay1_fr1,font=("Time New Roman",18,"bold"))
                    e_num.place(x=500,y=250)
                            

                    ema_l1=Label(pay1_fr1,text="EMAIL",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    ema_l1.place(x=250,y=350)
                    e_ema=Entry(pay1_fr1,font=("Time New Roman",18,"bold"))
                    e_ema.place(x=500,y=350)

                    ema_tot=Label(pay1_fr1,text="TOTAL AMOUNT",font=("Time New Roman",18,"bold"),bg="Light Grey")
                    ema_tot.place(x=250,y=450)
                    e_ema_tot=Entry(pay1_fr1,font=("Time New Roman",18,"bold"))
                    e_ema_tot.place(x=500,y=450)
                    e_ema_tot.insert(0,((int1_var.get())*300+(int2_var.get())*150+(int3_var.get())*50+(int4_var.get())*100+(int5_var.get())*200+(int6_var.get())*200+(int7_var.get())*250+(int8_var.get())*400+(int9_var.get())*200))

                    def pay_1():
                        msg.showinfo("Success","Successfully Ordered")
                        p3.destroy()
                        p5.destroy()
                        p7.destroy()
                    pay_dom=Button(pay1_fr1,text="PAY",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=pay_1)
                    pay_dom.place(x=900,y=200)

                    def cancel_p6():
                        p7.destroy()

                    pay1_dom=Button(pay1_fr1,text="CANCEL",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=cancel_p6)
                    pay1_dom.place(x=900,y=400)

                    with open("Form_details.csv",'r') as f5:            
                        d3=DictReader(f5)
                        for row in d3:
                            if row["Names"]==user_name:
                                e_nam.insert(0,row["Names"])
                                e_num.insert(0,row["Ph.No"])
                                e_ema.insert(0,row["Email"])
                che_non1=Button(dome_fr3,text="OK",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok_veg1)
                che_non1.place(x=900,y=400)
                
                def back_veg1():
                    p5.destroy()

                che_non1=Button(dome_fr3,text="Back",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=back_veg1)
                che_non1.place(x=700,y=400)
                            
        us_dom=Button(f_dom1,text="OK",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok2)
        us_dom.place(x=400,y=200)
        def back_op():
            p3.destroy()        
        us_ba=Button(f_dom1,text="Back",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=back_op)
        us_ba.place(x=400,y=400)



                        
                        
    else:
        msg.showerror("Error","Invalid username or password")
        
    e.delete(0,END)
    e1.delete(0,END)
us_bu=Button(f_ma1,text="Log in",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=login)
us_bu.place(x=400,y=300)
def click2():
    p1=Toplevel(p)
    p1.state("zoomed")
    p1.title("Sign in")
    tit_si=Label(p1,text="CREATE ACCOUNT",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
    tit_si.pack(fill=X)
    
    f_si1=Frame(p1,bg="Grey",height=800,width=1000)
    f_si1.pack(fill=BOTH,padx=20,pady=20)

    f_1=Frame(f_si1,bg="Light Grey",height=600,width=1200)
    f_1.place(x=130,y=50)

    l_s1=Label(f_1,text="FIRST NAME",font=("Time New Roman",15,"bold"),bg="Light Grey")
    l_s1.place(x=80,y=100)
    e_1=Entry(f_1,font=("Time New Roman",15,"bold"))
    e_1.place(x=270,y=100)

    l_s2=Label(f_1,text="LAST NAME",font=("Time New Roman",15,"bold"),bg="Light Grey")
    l_s2.place(x=600,y=100)
    e_2=Entry(f_1,font=("Time New Roman",15,"bold"))
    e_2.place(x=800,y=100)

    l_s3=Label(f_1,text="EMAIL",font=("Time New Roman",15,"bold"),bg="Light Grey")
    l_s3.place(x=80,y=200)
    e_3=Entry(f_1,font=("Time New Roman",15,"bold"))
    e_3.place(x=270,y=200)

    l_s4=Label(f_1,text="PHONE.NO",font=("Time New Roman",15,"bold"),bg="Light Grey")
    l_s4.place(x=600,y=200)
    e_4=Entry(f_1,font=("Time New Roman",15,"bold"))
    e_4.place(x=800,y=200)

    dob_na=Label(f_1,text="DATE OF BIRTH",font=("Time New Roman",15,"bold"),bg="Light Grey")
    dob_na.place(x=80,y=300)
    sp=Spinbox(f_1,from_=1,to=31,font=("Time New Roman",15,"bold"),width=3)
    sp.place(x=270,y=300)
    sp1=Spinbox(f_1,from_=1,to=12,font=("Time New Roman",15,"bold"),width=3)
    sp1.place(x=350,y=300)
    sp2=Spinbox(f_1,from_=1950,to=2026,font=("Time New Roman",15,"bold"),width=5)
    sp2.place(x=430,y=300)

    dob_na1=Label(f_1,text="ADDRESS",font=("Time New Roman",15,"bold"),bg="Light Grey")
    dob_na1.place(x=600,y=300)
    t1=Text(f_1,height=5,width=30,font=("Time New Roman",15,"bold"))
    t1.place(x=800,y=300)

    dob_na2=Label(f_1,text="NATIONALITY",font=("Time New Roman",15,"bold"),bg="Light Grey")
    dob_na2.place(x=80,y=400)
    a=IntVar()
    rd1=Radiobutton(f_1,text="INDIAN",variable=a,value=1,font=("Time New Roman",15,"bold"))
    rd1.place(x=270,y=400)
    rd2=Radiobutton(f_1,text="OTHERS",variable=a,value=2,font=("Time New Roman",15,"bold"))
    rd2.place(x=400,y=400)
    

    dob_na2=Label(f_1,text="GENDER",font=("Time New Roman",15,"bold"),bg="Light Grey")
    dob_na2.place(x=80,y=500)
    b=IntVar()
    gd1=Radiobutton(f_1,text="MALE",variable=b,value=1,font=("Time New Roman",15,"bold"))
    gd1.place(x=270,y=500)
    gd2=Radiobutton(f_1,text="FEMALE",variable=b,value=2,font=("Time New Roman",15,"bold"))
    gd2.place(x=400,y=500)

    def sub():
        f1_name=e_1.get()
        f2_name=e_2.get();f2_tot_name=(f1_name+" "+f2_name)
        f3_email=e_3.get()
        f4_phone=e_4.get();f4_int_ph=f4_phone
        fd1_day=sp.get()
        fd2_month=sp1.get()
        fd3_year=sp2.get();fd_tot=(fd1_day+"-"+fd2_month+"-"+fd3_year)
        f4_address=t1.get("1.0","end-1c")
        f5_national1=a.get()
        f6_gender=b.get()

        #print(f1_name)
        if not f1_name or not f2_name or not f3_email or not f4_phone or not fd1_day or not fd2_month or not fd3_year or not f4_address or not f5_national1 or not f6_gender:        
            msg.showwarning("Warning","Empty blanks")
        #print(type(f4_phone))
        else:
            
            if f5_national1==1:
                new_national="Indian"
            else:
                new_national="Others"
            
            if f6_gender==1:
                new_gender="Male"
            else:
                new_gender="Female"
            
            with open("Form_details.csv",'a',newline='')as f1:
                fh1=["Names","Email","Ph.No","DOB","Address","Gender","Nationality"]
                s1=DictWriter(f1,fieldnames=fh1)
                if f1.tell()==0:
                    s1.writeheader()
                s1.writerow({"Names":f2_tot_name,"Email":f3_email,"Ph.No":f4_int_ph,"DOB":fd_tot,"Address":f4_address,"Gender":new_gender,"Nationality":new_national})
            
            e_1.delete(0,END)
            e_2.delete(0,END)
            e_3.delete(0,END)
            e_4.delete(0,END)
            sp.delete(0,END)
            sp1.delete(0,END)
            sp2.delete(0,END)
            t1.delete("1.0", END)
            a.set(0)
            b.set(0)
            
            p2=Toplevel(p1)
            p2.state("zoomed")
            p2.title("User Name and Passward creation")
            tit_user=Label(p2,text="User Name/Password Creation",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
            tit_user.pack(fill=X)

            f_user=Frame(p2,bg="Grey",height=800,width=1000)
            f_user.pack(fill=BOTH,padx=20,pady=20)

            f_user1=Frame(f_user,bg="Light Grey",height=500,width=700)
            f_user1.place(x=380,y=100)

            l_user=Label(f_user1,text="PASSWORD",font=("Time New Roman",18,"bold"),bg="Light Grey")
            l_user.place(x=80,y=100)
            e_user=Entry(f_user1,font=("Time New Roman",18,"bold"))
            e_user.place(x=400,y=100)

            l1_user=Label(f_user1,text="CONFORM PASSWORD",font=("Time New Roman",18,"bold"),bg="Light Grey")
            l1_user.place(x=80,y=200)
            e1_user=Entry(f_user1,font=("Time New Roman",18,"bold"))
            e1_user.place(x=400,y=200)

            def ok1():
                if e_user.get()==e1_user.get():
                    user_name=(f2_tot_name)
                    user_pwd=e1_user.get()
                    with open("Form_user.csv",'a',newline='')as f2:
                        fh=["User Name","pwd"]
                        s2=DictWriter(f2,fieldnames=fh)
                        if f2.tell()==0:
                            s2.writeheader()
                        new_record1=({"User Name":user_name,"pwd":user_pwd})
                        s2.writerow(new_record1)
                    user_name1=(f"Account created successfully,The user name : {user_name}")
                    msg.showinfo("Success",user_name1)
                    
                else:
                    msg.showerror("Error","Enter valid password")

                p1.destroy()
                p2.destroy()
                    

            us_user=Button(f_user1,text="OK",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok1)
            us_user.place(x=400,y=300)        
            
        
    sub=Button(f_1,text="SUBMIT",font=("Time New Roman",15,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=sub)
    sub.place(x=900,y=500)

    
us_bu=Button(f_ma1,text="Sign in",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=click2)
us_bu.place(x=400,y=400)

def click_2():
    p.destroy()
us1_bu=Button(f_ma1,text="Exit",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=click_2)
us1_bu.place(x=100,y=400)

def click_3():
    
            
    p8=Toplevel(p)
    p8.state("zoomed")
    p8.title("feedback")
    tit_re_us=Label(p8,text="FEEDBACK",font=("Time New Roman",24,"bold"),bg="Light Green",padx=20,pady=20)
    tit_re_us.pack(fill=X)

    f_re1_us=Frame(p8,bg="Grey",height=800,width=1000)
    f_re1_us.pack(fill=BOTH,padx=20,pady=20)

    f_1=Frame(f_re1_us,bg="Light Grey",height=600,width=1200)
    f_1.place(x=130,y=50)

    l_s1_re=Label(f_1,text="Quality of food and Taste",font=("Time New Roman",18,"bold"),bg="Light Grey")
    l_s1_re.place(x=80,y=100)
    a=StringVar()
    a.set(0)
    rd1_1=Radiobutton(f_1,text="Good",variable=a,value="Good",font=("Time New Roman",15,"bold"))
    rd1_1.place(x=400,y=100)
    rd2_2=Radiobutton(f_1,text="Bad",variable=a,value="Bad",font=("Time New Roman",15,"bold"))
    rd2_2.place(x=530,y=100)
    rd3_3=Radiobutton(f_1,text="Worst",variable=a,value="Worst",font=("Time New Roman",15,"bold"))
    rd3_3.place(x=650,y=100)

    l_s2_re=Label(f_1,text="Food Packageing",font=("Time New Roman",18,"bold"),bg="Light Grey")
    l_s2_re.place(x=80,y=200)
    b=StringVar()
    b.set(0)
    rd1=Radiobutton(f_1,text="Good",variable=b,value="Good",font=("Time New Roman",15,"bold"))
    rd1.place(x=400,y=200)
    rd2=Radiobutton(f_1,text="Bad",variable=b,value="Bad",font=("Time New Roman",15,"bold"))
    rd2.place(x=530,y=200)
    rd3=Radiobutton(f_1,text="Worst",variable=b,value="Worst",font=("Time New Roman",15,"bold"))
    rd3.place(x=650,y=200)
  

    l_s1_re1=Label(f_1,text="Delivery service",font=("Time New Roman",18,"bold"),bg="Light Grey")
    l_s1_re1.place(x=80,y=300)
    c=StringVar()
    c.set(0)
    rd1_de=Radiobutton(f_1,text="Good",variable=c,value="Good",font=("Time New Roman",15,"bold"))
    rd1_de.place(x=400,y=300)
    rd2_de=Radiobutton(f_1,text="Bad",variable=c,value="Bad",font=("Time New Roman",15,"bold"))
    rd2_de.place(x=530,y=300)
    rd3_de=Radiobutton(f_1,text="Worst",variable=c,value="Worst",font=("Time New Roman",15,"bold"))
    rd3_de.place(x=650,y=300)
   

    l_s1_re2=Label(f_1,text="Customer service",font=("Time New Roman",18,"bold"),bg="Light Grey")
    l_s1_re2.place(x=80,y=400)
    d=StringVar()
    d.set(0)
    rd1_cu=Radiobutton(f_1,text="Good",variable=d,value="Good",font=("Time New Roman",15,"bold"))
    rd1_cu.place(x=400,y=400)
    rd2_cu=Radiobutton(f_1,text="Bad",variable=d,value="Bad",font=("Time New Roman",15,"bold"))
    rd2_cu.place(x=530,y=400)
    rd3_cu=Radiobutton(f_1,text="Worst",variable=d,value="Worst",font=("Time New Roman",15,"bold"))
    rd3_cu.place(x=650,y=400)
    

    l_s1_re2=Label(f_1,text="Hotel App performance",font=("Time New Roman",18,"bold"),bg="Light Grey")
    l_s1_re2.place(x=80,y=500)
    e=StringVar()
    e.set(0)
    rd1_ho=Radiobutton(f_1,text="Good",variable=e,value="Good",font=("Time New Roman",15,"bold"))
    rd1_ho.place(x=400,y=500)
    rd2_ho=Radiobutton(f_1,text="Bad",variable=e,value="Bad",font=("Time New Roman",15,"bold"))
    rd2_ho.place(x=530,y=500)
    rd3_ho=Radiobutton(f_1,text="Worst",variable=e,value="Worst",font=("Time New Roman",15,"bold"))
    rd3_ho.place(x=650,y=500)

    def ok_us():
        a1=a.get()
        b1=b.get()
        c1=c.get()
        d1=d.get()
        e12=e.get()
        with open("Feed_back.csv",'a',newline='')as f2:
            fh=["Quality","Package","Delivery service","Customer service"," App performance"]
            s2=DictWriter(f2,fieldnames=fh)
            if f2.tell()==0:
                s2.writeheader()
            new_record1=({"Quality":a1,"Package":b1,"Delivery service":c1,"Customer service":d1," App performance":e12})
            s2.writerow(new_record1)
        
        msg.showinfo("Feedback","Thank You")
        p8.destroy()
        
    che_dom1=Button(f_1,text="OK",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok_us)
    che_dom1.place(x=900,y=400)
    
    def ok_ex():
        p8.destroy()
    che_dom1=Button(f_1,text="Back",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=ok_ex)
    che_dom1.place(x=900,y=500)

    
us2_bu=Button(f_ma1,text="Feedback",font=("Time New Roman",18,"bold"),activebackground="Sea Green",activeforeground="white",width=10,relief=RAISED,padx=2,pady=2,command=click_3)
us2_bu.place(x=100,y=300)
p.mainloop()
