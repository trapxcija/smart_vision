#include "Arduino.h"
unsigned long NOW=1000;int PIN[64];std::string RX;SerialT Serial;
#include "net.h"
WiFiT WiFi;SpiffsT SPIFFS;
#include INO
static std::string dec(const std::string&s){std::string o;for(size_t i=0;i<s.size();i++){if(s[i]=='+')o+=' ';else if(s[i]=='%'){o+=(char)strtol(s.substr(i+1,2).c_str(),0,16);i+=2;}else o+=s[i];}return o;}
int main(){setup();std::string l;while(getline(std::cin,l)){auto a=l.find(' ');auto b=l.find(' ',a+1);std::string m=l.substr(0,a),p=l.substr(a+1,b==std::string::npos?b:b-a-1),q=b==std::string::npos?"":l.substr(b+1);
 if(m=="BTN"){int k=btn_pins[atoi(p.c_str())];NOW+=200;PIN[k]=1;loop();NOW+=200;PIN[k]=0;loop();std::cout<<"END"<<std::endl;continue;}
 AsyncWebServerRequest r;size_t i=0;while(i<q.size()){auto e=q.find('&',i);if(e==std::string::npos)e=q.size();auto kv=q.substr(i,e-i);auto z=kv.find('=');r.p.push_back({String(dec(kv.substr(0,z)).c_str()),String(dec(kv.substr(z+1)).c_str())});i=e+1;}
 bool ok=false;for(auto&x:server.r)if(x.p==p&&x.m==(m=="GET"?1:2)){x.h(&r);ok=true;break;} std::cout<<(ok?r.out:"N")<<"\nEND"<<std::endl;}}
