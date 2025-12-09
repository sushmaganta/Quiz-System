import time
allquestiondetails={'Python':{},'MySQL':{}}
user_details={'Python':[],'MySQL':[]}
admin_id='sushma'
admin_password='123'
while True:
    print('1.Admin')
    print('2.User')
    print('3.Exit')
    ch=input('choose one option: ')
    if ch=='1':
        id=input('Enter admin_id: ')
        password=input('Enter admin_password: ')
        if admin_id==id and admin_password==password:
            print('Admin login Successfully!')
            print()
            while True:
                print('1.Add question')
                print('2.Modify question')
                print('3.Delete question')
                print('4.View all questions')
                print('5.View all users')
                print('6.Logout')
                admin=input('choose one option: ')
                if admin=='1':
                    print("1.Python")
                    print('2.MySQL')
                    technology=input('Which technology do you want: ')
                    if technology=='1':
                        Python=allquestiondetails['Python']
                        a=len(Python)
                        question=input('Enter question: ')
                        option1=input('Enter option1: ')
                        option2=input('Enter option2: ')
                        option3=input('Enter option3: ')
                        option4=input('Enter option4: ')
                        answer=input('Enter answer: ')
                        if a==0:
                            Python[1]={'question':question,'option1':option1,'option2':option2,'option3':option3,'option4':option4,'answer':answer}
                            print('Question added successfully!')
                            print(allquestiondetails)
                        else:
                            Python[len(Python)+1]={'question':question,'option1':option1,'option2':option2,'option3':option3,'option4':option4,'answer':answer}
                            print('Question added successfully!')
                            print(allquestiondetails)
                    elif technology=='2':
                        MySQL=allquestiondetails['MySQL']
                        a=len(MySQL)
                        question=input('Enter question: ')
                        option1=input('Enter option1: ')
                        option2=input('Enter option2: ')
                        option3=input('Enter option3: ')
                        option4=input('Enter option4: ')
                        answer=input('Enter answer: ')
                        if a==0:
                            MySQL[1]={'question':question,'option1':option1,'option2':option2,'option3':option3,'option4':option4,'answer':answer}
                            print('Question added successfully!')
                            print(allquestiondetails)
                        else:
                            MySQL[len(MySQL)+1]={'question':question,'option1':option1,'option2':option2,'option3':option3,'option4':option4,'answer':answer}
                            print('Question added successfully!')
                            print(allquestiondetails)
                    else:
                        print("select correct one")
                        continue
                        
                elif admin=='2':
                         modify_question=int(input('Enter question to modify: '))
                         print('1.Python')
                         print('2.MySQL')
                         technology=input('Which technology do you want: ')
                         if technology=='1':
                              allquestiondetails['Python'][modify_question]['question']=input('Enter question: ')
                              allquestiondetails['Python'][modify_question]['option1']=input('Enter option1: ')
                              allquestiondetails['Python'][modify_question]['option2']=input('Enter option2: ')
                              allquestiondetails['Python'][modify_question]['option3']=input('Enter option3: ')
                              allquestiondetails['Python'][modify_question]['option4']=input('Enter option4: ')
                              allquestiondetails['Python'][modify_question]['answer']=input('Enter answer: ')
                              allquestiondetails['Python'][modify_question]={'question':allquestiondetails['Python'][modify_question]['question'],'option1':allquestiondetails['Python'][modify_question]['option1'],'option2':allquestiondetails['Python'][modify_question]['option2'],'option3':allquestiondetails['Python'][modify_question]['option3'],'option4':allquestiondetails['Python'][modify_question]['option4'],'answer':allquestiondetails['Python'][modify_question]['answer']}
                              print('Question modified successfully!')
                              print(allquestiondetails)
                         else:
                              allquestiondetails['MySQL'][modify_question]['question']=input('Enter question: ')
                              allquestiondetails['MySQL'][modify_question]['option1']=input('Enter option1: ')
                              allquestiondetails['MySQL'][modify_question]['option2']=input('Enter option2: ')
                              allquestiondetails['MySQL'][modify_question]['option3']=input('Enter option3: ')
                              allquestiondetails['MySQL'][modify_question]['option4']=input('Enter option4: ')
                              allquestiondetails['MySQL'][modify_question]['answer']=input('Enter answer: ')
                              allquestiondetails['MySQL'][modify_question]={'question':allquestiondetails['MySQL'][modify_question]['question'],'option1':allquestiondetails['MySQL'][modify_question]['option1'],'option2':allquestiondetails['MySQL'][modify_question]['option2'],'option3':allquestiondetails['MySQL'][modify_question]['option3'],'option4':allquestiondetails['MySQL'][modify_question]['option4'],'answer':allquestiondetails['MySQL'][modify_question]['answer']}
                              print('Question modified successfully!')
                              print(allquestiondetails)

                elif admin=='3':
                            delete_question=int(input('Enter question to delete: '))
                            print('1.Python')
                            print('2.MySQL')
                            technology=input('Which technology do you want: ')
                            if technology=='1':
                                allquestiondetails["Python"].pop(delete_question)
                                print('Question deleted successfully!')
                                print(allquestiondetails)
                            else:
                                allquestiondetails["MySQL"].pop(delete_question)
                                print('Question deleted successfully!')
                                print(allquestiondetails)

                elif admin=='4':
                   print(allquestiondetails)

                elif admin=='5':
                    print(user_details)
                    
                elif admin=='6':
                    break 
                    
        else:
            print('Invalid login')
            
    elif ch=='2':
        user_name=input('Enter your name: ')
        mobile_no=input('Enter your mobile number: ')
        if len(mobile_no)==10:
            print('Login Successgully!')
            print()
            ch=input("do you want to take quiz(yes/no):")
            if ch=="yes":
                print('1.Python')
                print('2.MySQL')
                technology=input('select technology you want: ')
                if technology=='1':
                    language=allquestiondetails['Python']
                elif technology=='2':
                    language=allquestiondetails['MySQL']
                else:
                    print('Invalid')
                    continue
                start=time.time()
                question_no=1
                score=0
                for q in language:
                    l=language[q]
                    print(f"question{question_no}:{l['question']}")
                    print(f"1.{l["option1"]}")
                    print(f"2.{l["option2"]}")
                    print(f"3.{l["option3"]}")
                    print(f"4.{l["option4"]}")
                    correct_answer=input("enter your answer").strip().lower()
                    if correct_answer==l["answer"].strip().lower():
                         print("correct")
                         score+=1
                    else:
                         print("wrong")
                         score-=0.5
                    question_no+=1
                end=time.time()
                print("your total score is:",score)
                print("total no of questions:",len(language))
                print("total time taken by user is:",end-start)
                user_details = {'user name': user_name,'mobile no': mobile_no,'score': score,'time': end-start}       
            elif ch=="no":
                continue
            else:
                print("please choose correct one")
                         
    elif ch=='3':
        break
    
    else:
        print('choose correct option')

    
                                
        
                        
                              
                                    
                                    
                            
                    

