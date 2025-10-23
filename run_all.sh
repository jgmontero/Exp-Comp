echo "Running C++ implementation..."

make -C ./C++/

echo "Compiling Java implementation..."

javac ./Java/Java_NxN.java
cd ./Java/

echo "Running Java implementation..."
java Java_NxN

echo "Running Python implementation..."

cd ..
python3 ./Python/Python_NxN.py

echo "Running Go implementation..."

go run ./Go/Go_NxN.go 

echo "moving results to Results folder..."

mkdir -p ./Results/
mv ./Python/Python_NxN_Results_Table.csv ./Results/
mv ./C++/C++_NxN_Results_Table_Optimized.csv ./Results/
mv ./Java/Java_NxN_Results_Table.csv ./Results/
mv ./Go/Go_NxN_Results_Table.csv ./Results/cd

echo "All done! Results are in the Results folder."