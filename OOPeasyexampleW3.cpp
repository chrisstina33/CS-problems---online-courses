#include <iostream>
using namespace std;
class Book{
    public:
    int year;
    string author;
    string title;
};

int main(){
    //Creez obiectul 1
    Book CarteNoua;
    
    //Setez atributele obiectului nou creat
    
    CarteNoua.year=1988;
    CarteNoua.author="Roald Dahl";
    CarteNoua.title="Matilda";
    
    //Creez obiectul 2
    
    Book CarteVeche;
    
    CarteVeche.year=1964;
    CarteVeche.author="Shel Silverstein";
    CarteVeche.title="The Giving Tree";
    
    cout<<CarteNoua.title<<", "<<CarteNoua.author<<", "<<CarteNoua.year<<"\n";
    cout<<CarteVeche.title<<", "<<CarteVeche.author<<", "<<CarteVeche.year;
    return 0;
    
}

