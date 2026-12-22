#pragma once
#include "Arduino.h"
#define HTTP_GET 1
#define HTTP_POST 2
struct IPAddress{String toString()const{return "192.168.4.1";}}; struct WiFiT{bool softAP(const char*,const char*,int,int,int){return true;} IPAddress softAPIP(){return {};}}; extern WiFiT WiFi;
struct DNSServer{void start(int,const char*,IPAddress){} void processNextRequest(){}};
struct SpiffsT{bool begin(bool){return true;}}; extern SpiffsT SPIFFS;
struct AsyncWebParameter{String n,v;String name()const{return n;}String value()const{return v;}};
struct AsyncResponseStream{std::string b;void print(const char*c){b+=c;}void printf(const char*f,...){char t[512];va_list a;va_start(a,f);vsnprintf(t,512,f,a);va_end(a);b+=t;}};
struct AsyncWebServerRequest{std::vector<AsyncWebParameter> p;std::string out;int params(){return p.size();} AsyncWebParameter*getParam(int i){return &p[i];} bool hasParam(const char*n,bool=false){for(auto&x:p)if(x.n==String(n))return true;return false;} AsyncWebParameter*getParam(const char*n,bool=false){for(auto&x:p)if(x.n==String(n))return &x;return nullptr;}
 void redirect(const char*u){out=std::string("R ")+u;} void send(int c,const char*t,const String&b){out="B "+std::to_string(c)+" "+t+" "+b.c_str();} AsyncResponseStream*beginResponseStream(const char*){return new AsyncResponseStream;} void send(AsyncResponseStream*r){out="B 200 text/html "+r->b;}};
struct AsyncWebHandler{virtual ~AsyncWebHandler(){} AsyncWebHandler&setFilter(int){return*this;} AsyncWebHandler&setDefaultFile(const char*){return*this;}};
#define ON_AP_FILTER 1
typedef std::function<void(AsyncWebServerRequest*)> H; struct AsyncWebServer{struct R{std::string p;int m;H h;};std::vector<R> r;AsyncWebHandler d;AsyncWebServer(int){} void on(const char*p,int m,H h){r.push_back({p,m,h});} AsyncWebHandler&serveStatic(const char*,SpiffsT&,const char*){return d;} AsyncWebHandler&addHandler(AsyncWebHandler*h){return*h;} void begin(){}};
