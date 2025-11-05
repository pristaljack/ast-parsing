from base_regex import RegexAnalyzer
class JavaScriptAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
        (r'\.forEach\s*\(', 'forEach'),
        (r'\.map\s*\(', 'map'),
        (r'\.filter\s*\(', 'filter'),
    ]
    FUNCTION_PATTERNS = [
        r'function\s+(\w+)',
        r'const\s+(\w+)\s*=\s*(?:async\s*)?\(',
        r'let\s+(\w+)\s*=\s*(?:async\s*)?\(',
        r'(\w+)\s*:\s*(?:async\s*)?function',
        r'(\w+)\s*=>\s*',
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:var|let|const)\s+(\w+)',
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\?.*:', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)']
    IMPORT_PATTERNS = [
        r'import\s+.*from\s+["\']([^"\']+)["\']',
        r'require\s*\(\s*["\']([^"\']+)["\']\s*\)'
    ]

class GoAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+.*\{', 'for'),
        (r'\bfor\s+range\s+', 'for-range'),
    ]
    FUNCTION_PATTERNS = [r'func\s+(\w+)\s*\(']
    VARIABLE_PATTERNS = [
        r'\bvar\s+(\w+)',
        r'\b(\w+)\s*:=',
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s+', r'\bswitch\s+', r'\bselect\s+']
    CLASS_PATTERNS = [r'type\s+(\w+)\s+struct']
    IMPORT_PATTERNS = [r'import\s+["\']([^"\']+)["\']']

class CSharpAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bforeach\s*\(', 'foreach'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [
        r'(?:public|private|protected|internal)?\s*(?:static\s+)?(?:async\s+)?\w+\s+(\w+)\s*\('
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:var|int|string|bool|double|float|decimal|char|byte|long)\s+(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'struct\s+(\w+)', r'interface\s+(\w+)']
    IMPORT_PATTERNS = [r'using\s+([^;]+);']

class RustAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s+in\s+', 'for'),
        (r'\bwhile\s+', 'while'),
        (r'\bloop\s*\{', 'loop'),
    ]
    FUNCTION_PATTERNS = [r'fn\s+(\w+)\s*\(']
    VARIABLE_PATTERNS = [r'\blet\s+(?:mut\s+)?(\w+)']
    CONDITIONAL_PATTERNS = [r'\bif\s+', r'\bmatch\s+']
    CLASS_PATTERNS = [r'struct\s+(\w+)', r'enum\s+(\w+)', r'trait\s+(\w+)']
    IMPORT_PATTERNS = [r'use\s+([^;]+);']

class PHPAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bforeach\s*\(', 'foreach'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [r'function\s+(\w+)\s*\(']
    VARIABLE_PATTERNS = [r'\$(\w+)']
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'interface\s+(\w+)', r'trait\s+(\w+)']
    IMPORT_PATTERNS = [
        r'(?:require|include)(?:_once)?\s*["\']([^"\']+)["\']',
        r'use\s+([^;]+);'
    ]

class CppAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [
        r'\w+\s+(\w+)\s*\([^)]*\)\s*\{',
        r'auto\s+(\w+)\s*\([^)]*\)\s*->',
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:int|char|float|double|bool|auto|string|void|long|short|unsigned)\s+(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'struct\s+(\w+)']
    IMPORT_PATTERNS = [r'#include\s*[<"]([^>"]+)[>"]']

class JavaAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [
        r'(?:public|private|protected)?\s*(?:static\s+)?(?:\w+)\s+(\w+)\s*\('
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:int|String|boolean|double|float|char|long|short|byte)\s+(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'interface\s+(\w+)', r'enum\s+(\w+)']
    IMPORT_PATTERNS = [r'import\s+([^;]+);']

class CAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [r'\w+\s+(\w+)\s*\([^)]*\)\s*\{']
    VARIABLE_PATTERNS = [
        r'\b(?:int|char|float|double|void|long|short|unsigned|signed)\s+(?:\*\s*)?(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'struct\s+(\w+)', r'union\s+(\w+)']
    IMPORT_PATTERNS = [r'#include\s*[<"]([^>"]+)[>"]']

class KotlinAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\.forEach\s*\{', 'forEach'),
        (r'\.map\s*\{', 'map'),
    ]
    FUNCTION_PATTERNS = [r'fun\s+(\w+)\s*\(']
    VARIABLE_PATTERNS = [r'\b(?:val|var)\s+(\w+)']
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bwhen\s*\(']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'object\s+(\w+)', r'interface\s+(\w+)']
    IMPORT_PATTERNS = [r'import\s+([^\s]+)']

class RubyAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s+in\s+', 'for'),
        (r'\bwhile\s+', 'while'),
        (r'\buntil\s+', 'until'),
        (r'\.each\s+do\s*', 'each'),
        (r'\.times\s+do\s*', 'times'),
        (r'\.map\s+do\s*', 'map'),
    ]
    FUNCTION_PATTERNS = [r'def\s+(\w+)']
    VARIABLE_PATTERNS = [r'@?(\w+)\s*=\s*']
    CONDITIONAL_PATTERNS = [r'\bif\s+', r'\bunless\s+', r'\bcase\s+']
    CLASS_PATTERNS = [r'class\s+(\w+)', r'module\s+(\w+)']
    IMPORT_PATTERNS = [r'require\s+["\']([^"\']+)["\']']

class OCamlAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s*=', 'for'),
        (r'\bwhile\s+', 'while'),
        (r'List\.iter', 'List.iter'),
        (r'List\.map', 'List.map'),
    ]
    FUNCTION_PATTERNS = [r'let\s+(?:rec\s+)?(\w+)\s+']
    VARIABLE_PATTERNS = [r'let\s+(\w+)\s*=']
    CONDITIONAL_PATTERNS = [r'\bif\s+.*\bthen', r'\bmatch\s+.*\bwith']
    CLASS_PATTERNS = [r'type\s+(\w+)', r'module\s+(\w+)']
    IMPORT_PATTERNS = [r'open\s+(\w+)']

class BashAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s+in\s+', 'for'),
        (r'\bwhile\s+', 'while'),
        (r'\buntil\s+', 'until'),
    ]
    FUNCTION_PATTERNS = [
        r'function\s+(\w+)',
        r'(\w+)\s*\(\s*\)\s*\{'
    ]
    VARIABLE_PATTERNS = [r'(\w+)=']
    CONDITIONAL_PATTERNS = [r'\bif\s+\[', r'\bcase\s+']
    CLASS_PATTERNS = []
    IMPORT_PATTERNS = [r'source\s+([^\s]+)', r'\.\s+([^\s]+)']

class VBAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bFor\s+\w+\s*=', 'For'),
        (r'\bFor\s+Each\s+', 'For Each'),
        (r'\bWhile\s+', 'While'),
        (r'\bDo\s+While\s+', 'Do While'),
    ]
    FUNCTION_PATTERNS = [
        r'(?:Sub|Function)\s+(\w+)\s*\(',
    ]
    VARIABLE_PATTERNS = [r'\bDim\s+(\w+)\s+As']
    CONDITIONAL_PATTERNS = [r'\bIf\s+.*\bThen', r'\bSelect\s+Case']
    CLASS_PATTERNS = [r'Class\s+(\w+)', r'Module\s+(\w+)']
    IMPORT_PATTERNS = [r'Imports\s+([^\s]+)']

class PerlAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bforeach\s+', 'foreach'),
        (r'\bwhile\s*\(', 'while'),
        (r'\buntil\s*\(', 'until'),
    ]
    FUNCTION_PATTERNS = [r'sub\s+(\w+)\s*\{']
    VARIABLE_PATTERNS = [r'(?:my|our|local)\s+[\$@%](\w+)']
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bunless\s*\(']
    CLASS_PATTERNS = [r'package\s+(\w+)']
    IMPORT_PATTERNS = [r'use\s+([^;]+);', r'require\s+([^;]+);']

class PascalAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s*:=', 'for'),
        (r'\bwhile\s+', 'while'),
        (r'\brepeat\s+', 'repeat'),
    ]
    FUNCTION_PATTERNS = [
        r'(?:procedure|function)\s+(\w+)',
    ]
    VARIABLE_PATTERNS = [r'\bvar\s+(\w+)\s*:']
    CONDITIONAL_PATTERNS = [r'\bif\s+.*\bthen', r'\bcase\s+']
    CLASS_PATTERNS = [r'type\s+(\w+)\s*=\s*class']
    IMPORT_PATTERNS = [r'uses\s+([^;]+);']

class CobolAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bPERFORM\s+.*\bTIMES', 'PERFORM TIMES'),
        (r'\bPERFORM\s+UNTIL', 'PERFORM UNTIL'),
        (r'\bPERFORM\s+VARYING', 'PERFORM VARYING'),
    ]
    FUNCTION_PATTERNS = [r'(\w+)\s+SECTION']
    VARIABLE_PATTERNS = [r'\b\d+\s+(\w+(?:-\w+)*)\s+PIC']
    CONDITIONAL_PATTERNS = [r'\bIF\s+', r'\bEVALUATE\s+']
    CLASS_PATTERNS = [r'CLASS\s+(\w+)']
    IMPORT_PATTERNS = [r'COPY\s+(\w+)']

class RAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'lapply\s*\(', 'lapply'),
        (r'sapply\s*\(', 'sapply'),
        (r'apply\s*\(', 'apply'),
    ]
    FUNCTION_PATTERNS = [
        r'(\w+)\s*<-\s*function',
        r'(\w+)\s*=\s*function',
    ]
    VARIABLE_PATTERNS = [
        r'(\w+)\s*<-',
        r'(\w+)\s*=',
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bifelse\s*\(']
    CLASS_PATTERNS = [r'setClass\s*\(\s*["\'](\w+)["\']']
    IMPORT_PATTERNS = [r'library\s*\(\s*(\w+)\s*\)', r'require\s*\(\s*(\w+)\s*\)']

class FortranAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bDO\s+\w+\s*=', 'DO'),
        (r'\bDO\s+WHILE', 'DO WHILE'),
    ]
    FUNCTION_PATTERNS = [
        r'(?:SUBROUTINE|FUNCTION)\s+(\w+)',
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:INTEGER|REAL|DOUBLE\s+PRECISION|COMPLEX|LOGICAL|CHARACTER)\s*(?:::)?\s*(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bIF\s*\(', r'\bSELECT\s+CASE']
    CLASS_PATTERNS = [r'TYPE\s+(\w+)', r'MODULE\s+(\w+)']
    IMPORT_PATTERNS = [r'USE\s+(\w+)']

class HaskellAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'map\s+', 'map'),
        (r'foldl\s+', 'foldl'),
        (r'foldr\s+', 'foldr'),
        (r'mapM\s+', 'mapM'),
    ]
    FUNCTION_PATTERNS = [r'(\w+)\s*::']
    VARIABLE_PATTERNS = [r'let\s+(\w+)\s*=', r'(\w+)\s*<-']
    CONDITIONAL_PATTERNS = [r'\bif\s+.*\bthen', r'\bcase\s+.*\bof']
    CLASS_PATTERNS = [r'data\s+(\w+)', r'newtype\s+(\w+)', r'class\s+(\w+)']
    IMPORT_PATTERNS = [r'import\s+(?:qualified\s+)?(\w+(?:\.\w+)*)']

class AssemblyAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bloop\b', 'loop'),
        (r'\bjmp\b', 'jmp'),
        (r'\bje\b|\bjne\b|\bjz\b', 'conditional jump'),
    ]
    FUNCTION_PATTERNS = [r'(\w+):']
    VARIABLE_PATTERNS = [r'\.(?:byte|word|long|quad)\s+(\w+)']
    CONDITIONAL_PATTERNS = [r'\bcmp\b', r'\btest\b']
    CLASS_PATTERNS = []
    IMPORT_PATTERNS = [r'\.include\s+"([^"]+)"']

class ObjectiveCAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s*\(', 'for'),
        (r'\bwhile\s*\(', 'while'),
        (r'\bdo\s*\{', 'do-while'),
    ]
    FUNCTION_PATTERNS = [
        r'[-+]\s*\([^)]+\)\s*(\w+)',
    ]
    VARIABLE_PATTERNS = [
        r'\b(?:int|float|double|BOOL|NSString|NSArray|NSDictionary|id)\s+\*?(\w+)'
    ]
    CONDITIONAL_PATTERNS = [r'\bif\s*\(', r'\bswitch\s*\(']
    CLASS_PATTERNS = [r'@interface\s+(\w+)', r'@implementation\s+(\w+)']
    IMPORT_PATTERNS = [r'#import\s*[<"]([^>"]+)[>"]']

class SwiftAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'\bfor\s+\w+\s+in\s+', 'for-in'),
        (r'\bwhile\s+', 'while'),
        (r'\brepeat\s+', 'repeat'),
        (r'\.forEach\s*\{', 'forEach'),
        (r'\.map\s*\{', 'map'),
    ]
    FUNCTION_PATTERNS = [r'func\s+(\w+)\s*\(']
    VARIABLE_PATTERNS = [r'\b(?:let|var)\s+(\w+)']
    CONDITIONAL_PATTERNS = [r'\bif\s+', r'\bguard\s+', r'\bswitch\s+']
    CLASS_PATTERNS = [
        r'class\s+(\w+)',
        r'struct\s+(\w+)',
        r'enum\s+(\w+)',
        r'protocol\s+(\w+)'
    ]
    IMPORT_PATTERNS = [r'import\s+(\w+)']

class PrologAnalyzer(RegexAnalyzer):
    LOOP_PATTERNS = [
        (r'forall\s*\(', 'forall'),
        (r'findall\s*\(', 'findall'),
        (r'bagof\s*\(', 'bagof'),
    ]
    FUNCTION_PATTERNS = [r'(\w+)\s*\([^)]*\)\s*:-']
    VARIABLE_PATTERNS = [r'\b([A-Z]\w*)']
    CONDITIONAL_PATTERNS = [r':-', r'\bif\b', r'\bthen\b']
    CLASS_PATTERNS = []
    IMPORT_PATTERNS = [r':-\s*use_module\(([^)]+)\)']
