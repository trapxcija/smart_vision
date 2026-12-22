#include "Arduino.h"
unsigned long NOW=0;int PIN[64];std::string RX;SerialT Serial;
void printTime(const uint8_t*);void printScore(int,int,const uint8_t*);void printName(int,int,const uint8_t*);void refresh();void match();void names(long);void matches();void first();
#include INO
int main(){setup();std::string l;while(getline(std::cin,l)){if(l.rfind("T ",0)==0){for(int i=atoi(l.c_str()+2);i>0;i--){NOW+=100;loop();}}else{RX=l;loop();}std::cout<<"END"<<std::endl;}}
