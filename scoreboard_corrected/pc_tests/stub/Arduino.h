#pragma once
#include <string>
#include <functional>
#include <vector>
#include <iostream>
#include <cstdarg>
#include <cstring>
#include <cstdio>
#include <cstdint>
#define HIGH 1
#define LOW 0
#define INPUT 0
class String{std::string s;public:String(){} String(const char*c):s(c?c:""){} explicit String(int v):s(std::to_string(v)){} explicit String(long v):s(std::to_string(v)){}
 String(const String&)=default; String&operator=(const String&)=default; String&operator=(const char*c){s=c?c:"";return*this;}
 const char*c_str()const{return s.c_str();} size_t length()const{return s.size();} bool concat(const char*c){s+=c;return true;} int toInt()const{return atoi(s.c_str());}
 int indexOf(const char*c)const{auto p=s.find(c);return p==std::string::npos?-1:(int)p;} bool equals(const char*c)const{return s==c;} void trim(){while(!s.empty()&&isspace(s.back()))s.pop_back();while(!s.empty()&&isspace(s[0]))s.erase(0,1);} void clear(){s.clear();}
 friend String operator+(const String&a,const String&b){return String((a.s+b.s).c_str());} friend String operator+(const char*a,const String&b){return String((a+b.s).c_str());} friend String operator+(const String&a,const char*b){return String((a.s+b).c_str());} bool operator==(const String&o)const{return s==o.s;}};
class StringSumHelper:public String{};
extern unsigned long NOW; extern int PIN[64]; extern std::string RX;
inline unsigned long millis(){return NOW;} inline void delay(int m){NOW+=m;} inline void pinMode(int,int){} inline int digitalRead(int p){return PIN[p];}
struct SerialT{void begin(int){} void println(){} void println(const String&s){std::cout<<"SER "<<s.c_str()<<"\n";} void println(const char*s){std::cout<<"SER "<<s<<"\n";} bool available(){return !RX.empty();} String readString(){String r(RX.c_str());RX.clear();return r;}}; extern SerialT Serial;
