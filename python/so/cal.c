int add(int a, int b)
{
	return a + b;
}

int sub(int a, int b)
{
	return a - b;
}

int stringLen(char * pStr)
{
	int strLen = 0;

	if(((void *)0) == pStr) { return strLen; }

	while(1){
		++strLen;

		if(*pStr == '\0') { break; }
		pStr++;
	}

	return strLen;
}

