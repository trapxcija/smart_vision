#pragma once
#include "Arduino.h"
enum G{GRAPHICS_OFF,GRAPHICS_ON};struct SPIDMD{SPIDMD(int,int,int,int,int,int){}void clearScreen(){std::cout<<"CLR\n";}void drawBox(int,int,int,int){}void drawFilledBox(int,int,int,int,G){}void selectFont(const uint8_t*){}void drawString(int x,int y,const String&s){std::cout<<"DRAW "<<x<<" "<<y<<" "<<s.c_str()<<"\n";}void drawLine(int,int,int,int){}void setBrightness(int){}void begin(){}};
